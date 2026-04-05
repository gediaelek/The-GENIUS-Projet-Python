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

class InscriptionOut(InscriptionBase):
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

class CoursOut(CoursBase):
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

class ProfilOut(ProfilBase):
    id: int
    etudiant_id: int
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Evaluation (One-to-Many)
# ====================
class EvaluationBase(BaseModel):
    titre: str
    type: str  # TP, Exam, Quiz
    note_max: float = 100.0
    cours_id: int

class EvaluationCreate(EvaluationBase):
    pass

class EvaluationOut(EvaluationBase):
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

class EtudiantOut(EtudiantBase):
    id: int
    model_config = ConfigDict(from_attributes=True)

# ====================
# Schémas Imbriqués (pour GET by ID)
# ====================
class EtudiantWithDetails(EtudiantOut):
    profil: Optional[ProfilOut] = None
    inscriptions: List[InscriptionOut] = []
    model_config = ConfigDict(from_attributes=True)

class CoursWithDetails(CoursOut):
    evaluations: List[EvaluationOut] = []
    model_config = ConfigDict(from_attributes=True)
