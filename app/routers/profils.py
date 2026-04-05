from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app import schemas, crud
from app.database import get_db

router = APIRouter()

# ====================
# PROFILS (Responsable : Membre 3)
# ====================

@router.get("/{etudiant_id}", response_model=schemas.ProfilResponse)
def lire_profil(etudiant_id: int, db: Session = Depends(get_db)):
    db_profil = crud.get_profil(db, etudiant_id=etudiant_id)
    if db_profil is None:
        raise HTTPException(status_code=404, detail="Profil non trouvé")
    return db_profil

@router.post("/", response_model=schemas.ProfilResponse)
def creer_profil(profil: schemas.ProfilCreate, db: Session = Depends(get_db)):
    # La logique de vérification One-to-One est gérée dans crud.create_profil
    return crud.create_profil(db=db, profil=profil)

@router.put("/{etudiant_id}", response_model=schemas.ProfilResponse)
def modifier_profil(etudiant_id: int, profil: schemas.ProfilBase, db: Session = Depends(get_db)):
    # On pourrait ajouter une fonction update_profil dans crud.py si besoin.
    # Pour l'instant, on utilise une logique simple ici ou on appelle crud.
    db_profil = crud.get_profil(db, etudiant_id=etudiant_id)
    if db_profil is None:
        raise HTTPException(status_code=404, detail="Profil non trouvé")
    
    for key, value in profil.model_dump().items():
        setattr(db_profil, key, value)
    db.commit()
    db.refresh(db_profil)
    return db_profil
