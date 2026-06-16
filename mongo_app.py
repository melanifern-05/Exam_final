import certifi
from datetime import datetime, timedelta
import random
from pymongo import MongoClient

# 🌟 Configuración con tus credenciales reales de MongoDB Atlas
MONGO_URI = "mongodb+srv://melanifn0585:M04YXw6fz6cdXjnC@cluster0.cqp148e.mongodb.net/"

def ejecutar_modulo_mongodb():
    try:
        # Conexión segura usando TLS/SSL y certifi para evitar bloqueos de red locales
        client = MongoClient(MONGO_URI, tlsCAFile=certifi.where())
        db = client["Universidad"]
        coleccion = db["logs_sistema"]
        
        print("======== INICIANDO PRUEBAS MONGODB ATLAS ========")
        
        # ----------------------------------------------------------------
        # ACTIVIDAD 9: Inserción Masiva Automatizada (100 documentos)
        # ----------------------------------------------------------------
        print("\n[Actividad 9] Generando e insertando 100 documentos en 'logs_sistema'...")
        
        usuarios = ["admin", "coordinador_acad", "soporte_it", "docente_mendoza", "alumno_valdez"]
        modulos = ["Estudiantes", "Cursos", "Inscripciones", "Calificaciones", "Seguridad"]
        acciones_por_modulo = {
            "Estudiantes": ["Registro de estudiante", "Actualización de dirección", "Baja de alumno"],
            "Cursos": ["Creación de nueva materia", "Asignación de docente", "Modificación de créditos"],
            "Inscripciones": ["Inscripción de alumno", "Cancelación de matrícula", "Cambio de grupo"],
            "Calificaciones": ["Subida de notas parciales", "Cierre de acta final", "Modificación de nota"],
            "Seguridad": ["Inicio de sesión exitoso", "Cambio de contraseña", "Intento de acceso fallido"]
        }
        
        documentos_nuevos = []
        fecha_base = datetime(2026, 6, 1)
        
        for i in range(100):
            mod = random.choice(modulos)
            acc = random.choice(acciones_por_modulo[mod])
            user = random.choice(usuarios)
            fecha_random = (fecha_base + timedelta(days=random.randint(0, 15))).strftime("%Y-%m-%d")
            ip_random = f"192.168.1.{random.randint(10, 99)}"
            
            doc = {
                "usuario": user,
                "accion": acc,
                "modulo": mod,
                "fecha": fecha_random,
                "ip": ip_random
            }
            documentos_nuevos.append(doc)
            
        # Inserción masiva en el clúster
        resultado_ins = coleccion.insert_many(documentos_nuevos)
        print(f"✔️ ¡Éxito! Se han registrado {len(resultado_ins.inserted_ids)} nuevos logs de auditoría.")
        
        # ----------------------------------------------------------------
        # ACTIVIDAD 10: Consultas Requeridas (MQL a Python)
        # ----------------------------------------------------------------
        print("\n=======================================================")
        print("ACTIVIDAD 10: EJECUCIÓN DE CONSULTAS SOLICITADAS")
        print("=======================================================")
        
        # Consulta 1: Mostrar todos los documentos almacenados
        print("\n[Consulta 1] Mostrando una muestra de los documentos en la colección:")
        total_docs = coleccion.count_documents({})
        print(f"    --> Total actual de registros en logs_sistema: {total_docs}")
        muestra_todos = coleccion.find().limit(3)
        for d in muestra_todos:
            print(f"    {d}")
            
        # Consulta 2: Mostrar únicamente los eventos del módulo Cursos
        print("\n[Consulta 2] Filtrando únicamente eventos del módulo 'Cursos':")
        query_cursos = {"modulo": "Cursos"}
        logs_cursos = coleccion.find(query_cursos).limit(4)
        for d in logs_cursos:
            print(f"    Módulo: {d['modulo']} | Acción: {d['accion']} | Usuario: {d['usuario']}")
            
        # Consulta 3: Mostrar los eventos realizados por un usuario específico
        usuario_especifico = "coordinador_acad"
        print(f"\n[Consulta 3] Filtrando únicamente eventos realizados por el usuario '{usuario_especifico}':")
        query_usuario = {"usuario": usuario_especifico}
        logs_usuario = coleccion.find(query_usuario).limit(4)
        for d in logs_usuario:
            print(f"    Usuario: {d['usuario']} | Módulo: {d['modulo']} | Acción: {d['accion']} | Fecha: {d['fecha']}")
            
        print("\n======== PRUEBAS COMPLETADAS CON ÉXITO ========")
        
    except Exception as e:
        print(f"\n❌ Error de conexión o ejecución: {e}")
    finally:
        if 'client' in locals():
            client.close()

if __name__ == "__main__":
    ejecutar_modulo_mongodb()