from fastapi import FastAPI
from .database import engine
from . import models
from .routers import etudiants, cours, profils, evaluations

# Crée toutes les tables si elles n'existent pas encore (utile en dev)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API Université",
    description=(
        "API REST complète pour la gestion d'une université simplifiée. "
        "Gère les étudiants, profils, cours, inscriptions et évaluations "
        "avec les trois types de relations SQLAlchemy : "
        "One-to-One, One-to-Many et Many-to-Many."
    ),
    version="1.0.0"
)

# =====================
# Branchement des Routers
# =====================
app.include_router(etudiants.router, prefix="/etudiants", tags=["Étudiants"])
app.include_router(profils.router, prefix="/profils", tags=["Profils"])
app.include_router(cours.router, tags=["Cours & Inscriptions"])
app.include_router(evaluations.router)
