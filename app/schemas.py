from typing import List, Optional
from pydantic import BaseModel, ConfigDict, EmailStr

# ====================
# Schémas Inscription (Many-to-Many avec Note)
# ====================
class InscriptionBase(BaseModel):
    etudiant_id: int
    cours_id: int
    note: Optional[float] = 0.0

class InscriptionCreate(InscriptionBase):
    pass

class InscriptionUpdate(BaseModel):
    note: float

class InscriptionResponse(InscriptionBase):
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Cours
# ====================
class CoursBase(BaseModel):
    titre: str
    description: Optional[str] = None
    credits: int

class CoursCreate(CoursBase):
    pass

class CoursResponse(CoursBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Profil
# ====================
class ProfilBase(BaseModel):
    photo_url: Optional[str] = None
    bio: Optional[str] = None
    facebook_url: Optional[str] = None
    linkedin_url: Optional[str] = None

class ProfilCreate(ProfilBase):
    etudiant_id: int

class ProfilResponse(ProfilBase):
    id: int
    etudiant_id: int
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Evaluation (One-to-Many)
# ====================
class EvaluationBase(BaseModel):
    type_eval: str  # TP, Exam, Quiz
    description: Optional[str] = None
    note_max: float = 100.0
    cours_id: int

class EvaluationCreate(EvaluationBase):
    pass

class EvaluationResponse(EvaluationBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Etudiant
# ====================
class EtudiantBase(BaseModel):
    prenom: str
    nom: str
    email: EmailStr

class EtudiantCreate(EtudiantBase):
    pass

class EtudiantResponse(EtudiantBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Imbriqués (pour GET by ID)
# ====================
class EtudiantWithDetails(EtudiantResponse):
    profil: Optional[ProfilResponse] = None
    inscriptions: List[InscriptionResponse] = []
    model_config = ConfigDict(from_attributes=True)

class CoursWithDetails(CoursResponse):
    evaluations: List[EvaluationResponse] = []
    model_config = ConfigDict(from_attributes=True)
