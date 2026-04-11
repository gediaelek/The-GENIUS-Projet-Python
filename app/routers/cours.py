"""
=============================================================================
ROUTEUR : Cours, Inscriptions et Evaluations
Responsables : Membre 3 (Cours de base) + Membre 4 (Inscriptions & Évaluations)
=============================================================================
Ce fichier doit contenir :

  Cours :
    GET    /cours                       → lister tous les cours
    GET    /cours/{id}/etudiants        → étudiants inscrits à un cours
    POST   /cours                       → créer un cours (Body: CoursCreate)

  Inscriptions (Many-to-Many avec note) :
    POST   /inscriptions                → inscrire un étudiant à un cours
                                          Body: { etudiant_id, cours_id }
    PUT    /inscriptions/{eid}/{cid}    → mettre à jour la note d'une inscription
                                          Body: { note: float }
    DELETE /inscriptions/{eid}/{cid}    → désinscrire un étudiant d'un cours

  Evaluations (One-to-Many depuis Cours) :
    GET    /cours/{id}/evaluations      → évaluations d'un cours
    POST   /evaluations                 → créer une évaluation (Body: EvaluationCreate)
    DELETE /evaluations/{id}            → supprimer une évaluation

Instructions :
  - Importer router depuis FastAPI : `router = APIRouter()`
  - Utiliser `Depends(get_db)` pour la session base de données
  - Lever HTTPException 404 si le cours, l'étudiant ou l'évaluation est introuvable
  - Lever HTTPException 400 si l'étudiant est déjà inscrit au cours
  - Dans main.py, brancher ce router avec : app.include_router(router)
=============================================================================
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas, crud
from app.database import get_db

router = APIRouter()

# ====================
# COURS
# ====================

@router.get("/", response_model=List[schemas.CoursResponse])
def lire_tous_les_cours(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_tous_les_cours(db, skip=skip, limit=limit)

@router.post("/", response_model=schemas.CoursResponse)
def creer_cours(cours: schemas.CoursCreate, db: Session = Depends(get_db)):
    return crud.create_cours(db=db, cours=cours)

@router.get("/{cours_id}/etudiants", response_model=List[schemas.EtudiantResponse])
def lire_etudiants_du_cours(cours_id: int, db: Session = Depends(get_db)):
    db_cours = crud.get_cours(db, cours_id=cours_id)
    if db_cours is None:
        raise HTTPException(status_code=404, detail="Cours non trouvé")
    # Retourner les étudiants via la relation de la classe Inscription
    return [ins.etudiant for ins in db_cours.inscriptions]

# ====================
# INSCRIPTIONS
# ====================

@router.post("/inscriptions/", response_model=schemas.InscriptionResponse)
def inscrire_etudiant(inscription: schemas.InscriptionCreate, db: Session = Depends(get_db)):
    # Vérifier l'existence de l'étudiant
    if not crud.get_etudiant(db, etudiant_id=inscription.etudiant_id):
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    # Vérifier l'existence du cours
    if not crud.get_cours(db, cours_id=inscription.cours_id):
        raise HTTPException(status_code=404, detail="Cours non trouvé")
    return crud.inscrire_etudiant(db=db, inscription=inscription)

@router.put("/inscriptions/{etudiant_id}/{cours_id}", response_model=schemas.InscriptionResponse)
def mettre_a_jour_note(etudiant_id: int, cours_id: int, note_update: schemas.InscriptionUpdate, db: Session = Depends(get_db)):
    return crud.modifier_note(db=db, etudiant_id=etudiant_id, cours_id=cours_id, note=note_update.note)

@router.delete("/inscriptions/{etudiant_id}/{cours_id}")
def desinscrire_etudiant(etudiant_id: int, cours_id: int, db: Session = Depends(get_db)):
    db_ins = crud.delete_inscription(db, etudiant_id=etudiant_id, cours_id=cours_id)
    if not db_ins:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")
    return {"message": "Désinscription réussie"}

# ====================
# ÉVALUATIONS
# ====================

@router.get("/{cours_id}/evaluations", response_model=List[schemas.EvaluationResponse])
def lire_evaluations_du_cours(cours_id: int, db: Session = Depends(get_db)):
    db_cours = crud.get_cours(db, cours_id=cours_id)
    if not db_cours:
        raise HTTPException(status_code=404, detail="Cours non trouvé")
    return crud.get_evaluations_par_cours(db, cours_id=cours_id)
