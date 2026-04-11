from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app import models, schemas, crud
from app.database import get_db

router = APIRouter(
    prefix="/evaluations",
    tags=["Évaluations"]
)

@router.post("/", response_model=schemas.EvaluationResponse, status_code=status.HTTP_201_CREATED)
def creer_evaluation(evaluation: schemas.EvaluationCreate, db: Session = Depends(get_db)):
    """
    Créer une nouvelle évaluation pour un cours. (Membre 4)
    """
    # Vérifier si le cours existe
    if not crud.get_cours(db, cours_id=evaluation.cours_id):
        raise HTTPException(status_code=404, detail="Cours non trouvé pour cette évaluation")
    return crud.create_evaluation(db=db, evaluation=evaluation)

@router.delete("/{evaluation_id}")
def supprimer_evaluation(evaluation_id: int, db: Session = Depends(get_db)):
    """
    Supprimer une évaluation par son ID. (Membre 4)
    """
    db_eval = crud.delete_evaluation(db, evaluation_id=evaluation_id)
    if not db_eval:
        raise HTTPException(status_code=404, detail="Évaluation non trouvée")
    return {"message": "Évaluation supprimée avec succès"}
