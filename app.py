from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from models import Estudiante, Curso, Inscripcion

DATABASE_URL = "postgresql://postgres:12345@localhost:5432/Universidad"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)

def ejecutar_crud_examen():
    session = SessionLocal()
    try:
        print("======== INICIANDO PRUEBAS CRUD SQLALCHEMY ORM ========")
        
        # [1] Registrar Estudiante
        print("\n[1] Registrando un nuevo estudiante...")
        nuevo_estudiante = Estudiante(
            ci="12345678-ORM", nombres="Andrés ORM Mendoza",
            correo="andres.orm@universidad.edu", estado="ACTIVO"
        )
        session.add(nuevo_estudiante)
        session.commit()
        print(f"✔️ Estudiante guardado con éxito. ID Asignado: {nuevo_estudiante.id_estudiante}")
        
        # [2] Registrar Curso
        print("\n[2] Registrando un nuevo curso...")
        nuevo_curso = Curso(
            nombre_curso="Ingeniería de Datos y Analítica", 
            creditos=5, id_docente=1, gestion="2026"
        )
        session.add(nuevo_curso)
        session.commit()
        print(f"✔️ Curso guardado con éxito. ID Asignado: {nuevo_curso.id_curso}")
        
        # [3] Registrar Inscripción
        print("\n[3] Registrando una nueva inscripción...")
        nueva_ins = Inscripcion(id_estudiante=nuevo_estudiante.id_estudiante, id_curso=nuevo_curso.id_curso)
        session.add(nueva_ins)
        session.commit()
        print(f"✔️ Inscripción guardada con éxito. ID Asignado: {nueva_ins.id_inscripcion}")
        
        # [4] Buscar Estudiante por ID
        id_buscar = nuevo_estudiante.id_estudiante
        print(f"\n[4] Buscando estudiante por ID ({id_buscar})...")
        alumno = session.get(Estudiante, id_buscar)
        if alumno:
            print(f"✔️ Encontrado: {alumno.nombres} | Correo: {alumno.correo}")
            
        # [5] Mostrar Cursos Inscritos
        print(f"\n[5] Listando cursos de: {alumno.nombres if alumno else id_buscar}...")
        stmt_cursos = select(Inscripcion).where(Inscripcion.id_estudiante == id_buscar)
        inscripciones = session.scalars(stmt_cursos).all()
        for ins in inscripciones:
            print(f"    - -> {ins.curso.nombre_curso} (Gestión: {ins.curso.gestion})")
            
        # [6] Listado General
        print("\n[6] Listado general de estudiantes (Muestra primeros 5):")
        stmt_general = select(Estudiante).limit(5)
        estudiantes = session.scalars(stmt_general).all()
        for est in estudiantes:
            print(f"    ID: {est.id_estudiante} | Nombre: {est.nombres} | Estado: {est.estado}")
            
        print("\n=======================================================")
    except Exception as e:
        session.rollback()
        print(f"\n❌ Error detectado durante el proceso: {e}")
    finally:
        session.close()

if __name__ == "__main__":
    ejecutar_crud_examen()