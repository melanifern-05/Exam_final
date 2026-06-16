from datetime import date
from typing import List, Optional
from sqlalchemy import ForeignKey, String, Date, Integer, CheckConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
    pass

class Estudiante(Base):
    __tablename__ = 'estudiantes'
    __table_args__ = (
        CheckConstraint("estado IN ('ACTIVO', 'INACTIVO', 'SUSPENDIDO')", name='chk_estado_estudiante'),
        {'schema': 'examen_bd2'}
    )
    
    id_estudiante: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    ci: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    nombres: Mapped[str] = mapped_column(String(120), nullable=False)
    correo: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    fecha_registro: Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    estado: Mapped[str] = mapped_column(String(20), default='ACTIVO', nullable=False)
    
    inscripciones: Mapped[List["Inscripcion"]] = relationship("Inscripcion", back_populates="estudiante")

class Curso(Base):
    __tablename__ = 'cursos'
    __table_args__ = {'schema': 'examen_bd2'}
    
    id_curso: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nombre_curso: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    creditos: Mapped[int] = mapped_column(Integer, nullable=False)
    id_docente: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    gestion: Mapped[str] = mapped_column(String(20), nullable=False)
    
    inscripciones: Mapped[List["Inscripcion"]] = relationship("Inscripcion", back_populates="curso")

class Inscripcion(Base):
    __tablename__ = 'inscripciones'
    __table_args__ = {'schema': 'examen_bd2'}
    
    id_inscripcion: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_estudiante: Mapped[int] = mapped_column(ForeignKey('examen_bd2.estudiantes.id_estudiante', ondelete='CASCADE'), nullable=False)
    id_curso: Mapped[int] = mapped_column(ForeignKey('examen_bd2.cursos.id_curso', ondelete='CASCADE'), nullable=False)
    fecha_inscripcion: Mapped[date] = mapped_column(Date, default=date.today, nullable=False)
    
    estudiante: Mapped["Estudiante"] = relationship("Estudiante", back_populates="inscripciones")
    curso: Mapped["Curso"] = relationship("Curso", back_populates="inscripciones")