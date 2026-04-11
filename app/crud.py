from sqlalchemy.orm import Session
from . import models, schemas
from fastapi import HTTPException

# ====================
# ÉTUDIANTS
# ====================
def get_etudiant(db: Session, etudiant_id: int):
    return db.query(models.Etudiant).filter(models.Etudiant.id == etudiant_id).first()

def get_etudiants(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Etudiant).offset(skip).limit(limit).all()

def create_etudiant(db: Session, etudiant: schemas.EtudiantCreate):
    db_etudiant = models.Etudiant(**etudiant.model_dump())
    db.add(db_etudiant)
    db.commit()
    db.refresh(db_etudiant)
    return db_etudiant

def update_etudiant(db: Session, etudiant_id: int, etudiant: schemas.EtudiantCreate):
    db_etudiant = get_etudiant(db, etudiant_id)
    if db_etudiant:
        for key, value in etudiant.model_dump().items():
            setattr(db_etudiant, key, value)
        db.commit()
        db.refresh(db_etudiant)
    return db_etudiant

def delete_etudiant(db: Session, etudiant_id: int):
    db_etudiant = get_etudiant(db, etudiant_id)
    if db_etudiant:
        db.delete(db_etudiant)
        db.commit()
    return db_etudiant

# ====================
# PROFILS
# ====================
def get_profil(db: Session, etudiant_id: int):
    return db.query(models.Profil).filter(models.Profil.etudiant_id == etudiant_id).first()

def create_profil(db: Session, profil: schemas.ProfilCreate):
    # Vérifier si l'étudiant existe
    db_etudiant = get_etudiant(db, profil.etudiant_id)
    if not db_etudiant:
        raise HTTPException(status_code=404, detail="Étudiant non trouvé")
    
    # Vérifier si un profil existe déjà
    db_existing = get_profil(db, profil.etudiant_id)
    if db_existing:
        raise HTTPException(status_code=400, detail="L'étudiant a déjà un profil")

    db_profil = models.Profil(**profil.model_dump())
    db.add(db_profil)
    db.commit()
    db.refresh(db_profil)
    return db_profil

# ====================
# COURS
# ====================
def get_cours(db: Session, cours_id: int):
    return db.query(models.Cours).filter(models.Cours.id == cours_id).first()

def get_tous_les_cours(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Cours).offset(skip).limit(limit).all()

def create_cours(db: Session, cours: schemas.CoursCreate):
    db_cours = models.Cours(**cours.model_dump())
    db.add(db_cours)
    db.commit()
    db.refresh(db_cours)
    return db_cours

# ====================
# INSCRIPTIONS (Many-to-Many avec Note)
# ====================
def inscrire_etudiant(db: Session, inscription: schemas.InscriptionCreate):
    # Vérifier doublon
    db_existing = db.query(models.Inscription).filter(
        models.Inscription.etudiant_id == inscription.etudiant_id,
        models.Inscription.cours_id == inscription.cours_id
    ).first()
    
    if db_existing:
        raise HTTPException(status_code=400, detail="Déjà inscrit à ce cours")

    db_inscription = models.Inscription(**inscription.model_dump())
    db.add(db_inscription)
    db.commit()
    db.refresh(db_inscription)
    return db_inscription

def modifier_note(db: Session, etudiant_id: int, cours_id: int, note: float):
    db_ins = db.query(models.Inscription).filter(
        models.Inscription.etudiant_id == etudiant_id,
        models.Inscription.cours_id == cours_id
    ).first()
    
    if not db_ins:
        raise HTTPException(status_code=404, detail="Inscription non trouvée")
    
    db_ins.note = note
    db.commit()
    db.refresh(db_ins)
    return db_ins

def delete_inscription(db: Session, etudiant_id: int, cours_id: int):
    db_ins = db.query(models.Inscription).filter(
        models.Inscription.etudiant_id == etudiant_id,
        models.Inscription.cours_id == cours_id
    ).first()
    if db_ins:
        db.delete(db_ins)
        db.commit()
    return db_ins

# ====================
# ÉVALUATIONS
# ====================
def create_evaluation(db: Session, evaluation: schemas.EvaluationCreate):
    db_eval = models.Evaluation(**evaluation.model_dump())
    db.add(db_eval)
    db.commit()
    db.refresh(db_eval)
    return db_eval

def get_evaluations_par_cours(db: Session, cours_id: int):
    return db.query(models.Evaluation).filter(models.Evaluation.cours_id == cours_id).all()

def delete_evaluation(db: Session, evaluation_id: int):
    db_eval = db.query(models.Evaluation).filter(models.Evaluation.id == evaluation_id).first()
    if db_eval:
        db.delete(db_eval)
        db.commit()
    return db_eval
