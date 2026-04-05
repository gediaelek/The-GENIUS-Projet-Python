from sqlalchemy import Column, Integer, String, ForeignKey, Float, Text
from sqlalchemy.orm import relationship
from .database import Base

# =============================================================================
# Table de liaison Many-to-Many : Etudiant <-> Cours
# Transformée en classe pour pouvoir stocker la note d'inscription
# =============================================================================
class Inscription(Base):
    __tablename__ = "inscriptions"

    etudiant_id = Column(Integer, ForeignKey("etudiants.id"), primary_key=True)
    cours_id = Column(Integer, ForeignKey("cours.id"), primary_key=True)

    # Attribut supplémentaire sur la relation Many-to-Many
    note = Column(Float, nullable=True)

    # Relations retour vers les entités parentes
    etudiant = relationship("Etudiant", back_populates="inscriptions")
    cours = relationship("Cours", back_populates="inscriptions")


# =============================================================================
# Entité Etudiant
# Relations :
#   - One-to-One  -> Profil      (uselist=False)
#   - Many-to-Many -> Cours      (via Inscription)
# =============================================================================
class Etudiant(Base):
    __tablename__ = "etudiants"

    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, index=True, nullable=False)
    prenom = Column(String, index=True, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)

    # One-to-One : un étudiant a exactement un profil
    profil = relationship(
        "Profil",
        back_populates="etudiant",
        uselist=False,
        cascade="all, delete-orphan"
    )

    # Many-to-Many via la classe Inscription
    inscriptions = relationship(
        "Inscription",
        back_populates="etudiant",
        cascade="all, delete-orphan"
    )


# =============================================================================
# Entité Profil
# Relations :
#   - One-to-One -> Etudiant  (ForeignKey unique)
# =============================================================================
class Profil(Base):
    __tablename__ = "profils"

    id = Column(Integer, primary_key=True, index=True)
    photo_url = Column(String, nullable=True)
    bio = Column(Text, nullable=True)
    reseaux = Column(String, nullable=True)   # ex: "twitter: @x, linkedin: /in/y"

    # Clé étrangère unique → garantit le One-to-One
    etudiant_id = Column(Integer, ForeignKey("etudiants.id"), unique=True, nullable=False)

    # One-to-One : un profil appartient à un seul étudiant
    etudiant = relationship("Etudiant", back_populates="profil")


# =============================================================================
# Entité Cours
# Relations :
#   - One-to-Many  -> Evaluation  (un cours a plusieurs évaluations)
#   - Many-to-Many -> Etudiant    (via Inscription)
# =============================================================================
class Cours(Base):
    __tablename__ = "cours"

    id = Column(Integer, primary_key=True, index=True)
    titre = Column(String, index=True, nullable=False)
    description = Column(Text, nullable=True)
    credits = Column(Integer, nullable=False)

    # One-to-Many : un cours possède plusieurs évaluations
    evaluations = relationship(
        "Evaluation",
        back_populates="cours",
        cascade="all, delete-orphan"
    )

    # Many-to-Many via la classe Inscription
    inscriptions = relationship(
        "Inscription",
        back_populates="cours",
        cascade="all, delete-orphan"
    )


# =============================================================================
# Entité Evaluation
# Relations :
#   - Many-to-One -> Cours  (plusieurs évaluations pour un cours)
# =============================================================================
class Evaluation(Base):
    __tablename__ = "evaluations"

    id = Column(Integer, primary_key=True, index=True)
    type_eval = Column(String, nullable=False)   # ex: "TP", "Examen", "Quiz"
    description = Column(Text, nullable=True)
    note_max = Column(Float, nullable=False, default=100.0)

    # Clé étrangère vers Cours
    cours_id = Column(Integer, ForeignKey("cours.id"), nullable=False)

    # Many-to-One : une évaluation appartient à un cours
    cours = relationship("Cours", back_populates="evaluations")
