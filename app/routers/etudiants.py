"""
=============================================================================
ROUTEUR : Etudiants et Profils
Responsable : Membre 2
=============================================================================
Ce fichier doit contenir :

  Etudiants :
    GET    /etudiants                  → lister tous les étudiants
    GET    /etudiants/{id}             → un étudiant + son profil (jointure)
    GET    /etudiants/{id}/cours       → cours auxquels l'étudiant est inscrit
    POST   /etudiants                  → créer un étudiant (Body: EtudiantCreate)
    PUT    /etudiants/{id}             → modifier un étudiant (Body: EtudiantCreate)
    DELETE /etudiants/{id}             → supprimer un étudiant

  Profils :
    GET    /profils/{etudiant_id}      → obtenir le profil d'un étudiant
    POST   /profils                    → créer/assigner un profil (Body: ProfilCreate)
    PUT    /profils/{etudiant_id}      → modifier le profil d'un étudiant

Instructions :
  - Importer router depuis FastAPI : `router = APIRouter()`
  - Utiliser `Depends(get_db)` pour la session base de données
  - Lever HTTPException 404 si l'étudiant ou le profil est introuvable
  - Lever HTTPException 400 si un profil existe déjà pour cet étudiant (One-to-One)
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
# ÉTUDIANTS
# ====================

@router.get("/", response_model=List[schemas.EtudiantOut])
def lire_etudiants(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.get_etudiants(db, skip=skip, limit=limit)

@router.get("/{etudiant_id}", response_model=schemas.EtudiantWithDetails)
def lire_un_etudiant(etudiant_id: int, db: Session = Depends(get_db)):
    db_etudiant = crud.get_etudiant(db, etudiant_id=etudiant_id)
    if db_etudiant is None:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    return db_etudiant

@router.post("/", response_model=schemas.EtudiantOut)
def creer_etudiant(etudiant: schemas.EtudiantCreate, db: Session = Depends(get_db)):
    return crud.create_etudiant(db=db, etudiant=etudiant)

@router.put("/{etudiant_id}", response_model=schemas.EtudiantOut)
def modifier_etudiant(etudiant_id: int, etudiant: schemas.EtudiantCreate, db: Session = Depends(get_db)):
    db_etudiant = crud.update_etudiant(db, etudiant_id=etudiant_id, etudiant=etudiant)
    if db_etudiant is None:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    return db_etudiant

@router.delete("/{etudiant_id}")
def supprimer_etudiant(etudiant_id: int, db: Session = Depends(get_db)):
    crud.delete_etudiant(db, etudiant_id=etudiant_id)
    return {"message": "Étudiant supprimé avec succès"}

# ====================
# PROFILS
# ====================

@router.get("/profils/{etudiant_id}", response_model=schemas.ProfilOut)
def lire_profil(etudiant_id: int, db: Session = Depends(get_db)):
    db_profil = crud.get_profil(db, etudiant_id=etudiant_id)
    if db_profil is None:
        raise HTTPException(status_code=404, detail="Profil non trouvé")
    return db_profil

@router.post("/profils/", response_model=schemas.ProfilOut)
def creer_profil(profil: schemas.ProfilCreate, db: Session = Depends(get_db)):
    return crud.create_profil(db=db, profil=profil)
