# Integrantes: Samuel Álvarez, Hans Cardeño y Juan Pablo Villota

from conexion_mysql import *
from conexion_mongo import *


def precargar_mysql():
    """Crea las tablas e inserta usuarios, pacientes, muestras y antibiogramas de prueba en MySQL"""
    try:
        crear_tablas_mysql()

        if len(ver_pacientes()) > 0:
            print("Aviso: MySQL ya tiene datos cargados. No se duplicaron registros.")
            return

        # 1. Administradores y Bacteriólogos (coinciden con usuarios_credenciales.csv)
        crear_administrador("Samuel Alvarez", "admin")
        crear_usuario("Hans", "hans", "Bacteriologo")
        crear_usuario("Juan Pablo", "juanpablo", "Bacteriologo")

        # 2. Pacientes de prueba
        crear_paciente("Carlos Mendoza", 64, "UCI")
        crear_paciente("Laura Restrepo", 32, "Urgencias")
        crear_paciente("Andres Gomez", 48, "Hospitalización")
        crear_paciente("Mariana Silva", 71, "UCI")

        # 3. Muestras y cultivos
        crear_muestra(1, "Sangre/Hemocultivo", "Klebsiella pneumoniae", "Negativo", "2026-11-20")
        crear_muestra(2, "Orina", "Escherichia coli", "Negativo", "2026-11-22")
        crear_muestra(3, "Esputo", "Staphylococcus aureus", "Positivo", "2026-11-25")
        crear_muestra(4, "LCR", "Pseudomonas aeruginosa", "Negativo", "2026-11-27")

        # 4. Antibiogramas (Muestra 1 es resistente a 4 familias -> activa alerta MDR)
        crear_antibiograma(1, "Meropenem", "Carbapenémicos", 16.0)
        crear_antibiograma(1, "Ciprofloxacina", "Fluoroquinolonas", 8.0)
        crear_antibiograma(1, "Amikacina", "Aminoglucósidos", 32.0)
        crear_antibiograma(1, "Ceftriaxona", "Cefalosporinas", 16.0)

        crear_antibiograma(2, "Nitrofurantoina", "Nitrofuranos", 0.5)
        crear_antibiograma(2, "Ampicilina", "Penicilinas", 2.0)

        crear_antibiograma(3, "Vancomicina", "Glucopéptidos", 0.5)
        crear_antibiograma(3, "Oxacilina", "Penicilinas", 8.0)

        crear_antibiograma(4, "Cefepime", "Cefalosporinas", 1.0)
        crear_antibiograma(4, "Gentamicina", "Aminoglucósidos", 0.5)

        print("Datos de prueba cargados correctamente en MySQL.")
    except Exception as error:
        print("Error al precargar datos en MySQL:", error)


def precargar_mongo():
    """Inserta documentos de prueba en las 3 colecciones de MongoDB Atlas"""
    try:
        if len(ver_notas()) > 0:
            print("Aviso: MongoDB ya tiene datos cargados. No se duplicaron documentos.")
            return

        # 1. Notas microscópicas
        crear_nota(1, "Colonias mucoides grandes", "Rosado", "Gamma", "Entero", "Fermentado", "37 C, Aerobio, 24h", "Alerta MDR - UCI")
        crear_nota(2, "Colonias circulares planas", "Blanco", "Beta", "Liso", "Característico", "37 C, Aerobio, 18h", "Ninguna")
        crear_nota(3, "Colonias doradas brillantes", "Amarillo dorado", "Beta", "Entero", "Suave", "37 C, Aerobio, 24h", "Vigilancia MRSA")

        # 2. Archivos adjuntos
        crear_archivo(1, "Tinción Gram", "evidencias/gram_klebsiella_01.png", "1920x1080, 100x, Bacilos Gram negativos")
        crear_archivo(2, "Placa Petri", "evidencias/agar_macconkey_02.png", "1280x720, Agar MacConkey")
        crear_archivo(3, "MALDI-TOF", "evidencias/espectro_staph_03.png", "Score 2.35, Identificación confirmada")

        # 3. Telemetría de incubadoras
        crear_telemetria(1, 37.0, 5.0, 85.0, 12)
        crear_telemetria(2, 36.8, 5.0, 82.0, 24)
        crear_telemetria(3, 38.5, 5.2, 88.0, 48)

        print("Datos de prueba cargados correctamente en MongoDB Atlas.")
    except Exception as error:
        print("Error al precargar datos en MongoDB:", error)


def ejecutar_precarga():
    """Ejecuta la carga inicial completa en MySQL y MongoDB"""
    print("\n--- INICIANDO PRECARGA DE DATOS ---")
    precargar_mysql()
    precargar_mongo()
    print("--- PRECARGA FINALIZADA ---\n")


ejecutar_precarga()