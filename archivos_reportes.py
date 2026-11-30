import csv
import json
import os
from datetime import datetime
from validaciones import *
from conexion_mysql import *
from conexion_mongo import *
from analisis import *


def exportar_reporte_csv():
    """Exporta un reporte consolidado en formato CSV cruzando pacientes, muestras,
    antibiogramas y clasificación MDR desde MySQL"""
    pacientes = ver_pacientes()
    muestras = ver_muestras()
    antibiogramas = ver_antibiogramas()

    if len(antibiogramas) == 0:
        print("No hay datos de antibiogramas para exportar a CSV")
        return None

    ids_mdr = detectar_mdr()
    nombre_archivo = "reporte_epidemiologico.csv"

    with open(nombre_archivo, mode="w", newline="", encoding="utf-8") as archivo:
        escritor = csv.writer(archivo)
        escritor.writerow([
            "ID_Antibiograma", "ID_Muestra", "Paciente", "Servicio",
            "Tipo_Muestra", "Microorganismo", "Gram", "Fecha",
            "Antibiotico", "Familia", "CMI_ug_mL", "Interpretacion", "Es_MDR"
        ])

        for a in antibiogramas:
            muestra = buscar_muestra(a[1], muestras)
            if muestra:
                paciente = buscar_paciente(muestra[1], pacientes)
                tipo = muestra[2]
                bacteria = muestra[3]
                gram = muestra[4]
                fecha = muestra[5]
            else:
                paciente = None
                tipo = "Desconocido"
                bacteria = "Desconocida"
                gram = "Desconocido"
                fecha = "Desconocida"

            if paciente:
                nombre_pac = paciente[1]
                servicio = paciente[3]
            else:
                nombre_pac = "Desconocido"
                servicio = "Desconocido"

            if a[1] in ids_mdr:
                es_mdr = "SI"
            else:
                es_mdr = "NO"

            escritor.writerow([
                a[0], a[1], nombre_pac, servicio,
                tipo, bacteria, gram, fecha,
                a[2], a[3], a[4], a[5], es_mdr
            ])

    print(f"\nReporte CSV generado correctamente: '{nombre_archivo}'")
    return nombre_archivo


def generar_informe_paciente_txt():
    """Genera un informe clínico individual en formato TXT para un paciente específico,
    integrando sus muestras y antibiogramas (MySQL) con notas, telemetría
    y archivos adjuntos (MongoDB)"""
    pacientes = ver_pacientes()
    if len(pacientes) == 0:
        print("No hay pacientes registrados en MySQL")
        return None

    id_paciente = pedir_entero("Ingresa el ID del paciente para generar el informe TXT: ")
    paciente = buscar_paciente(id_paciente, pacientes)

    if not paciente:
        print(f"Error: No se encontró ningún paciente con ID {id_paciente}")
        return None

    muestras = ver_muestras()
    antibiogramas = ver_antibiogramas()
    notas = ver_notas()
    archivos = ver_archivos()
    telemetrias = ver_telemetrias()

    nombre_archivo = f"informe_paciente_{id_paciente}.txt"
    fecha_gen = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(nombre_archivo, mode="w", encoding="utf-8") as f:
        f.write("============================================================\n")
        f.write("        UMBRELLA CORPS | INFORME CLÍNICO         \n")
        f.write("============================================================\n")
        f.write(f"Fecha de generación: {fecha_gen}\n\n")
        f.write("DATOS DEL PACIENTE\n")
        f.write(f"  ID:       {paciente[0]}\n")
        f.write(f"  Nombre:   {paciente[1]}\n")
        f.write(f"  Edad:     {paciente[2]} años\n")
        f.write(f"  Servicio: {paciente[3]}\n")
        f.write("------------------------------------------------------------\n")

        tiene_muestras = False
        for m in muestras:
            if m[1] == id_paciente:
                tiene_muestras = True
                id_m = m[0]
                f.write(f"\nMUESTRA #{id_m} | Tipo: {m[2]} | Fecha: {m[5]}\n")
                f.write(f"Microorganismo: {m[3]} | Tinción de Gram: {m[4]}\n")

                f.write("  Antibiogramas (CMI):\n")
                hay_ab = False
                for a in antibiogramas:
                    if a[1] == id_m:
                        hay_ab = True
                        f.write(f"-{a[2]} ({a[3]}): CMI = {a[4]} ug/mL - {a[5]}\n")
                if not hay_ab:
                    f.write(" - Sin antibiogramas registrados.\n")

                f.write("  Notas Microscópicas (MongoDB):\n")
                hay_notas = False
                for n in notas:
                    if n["id_muestra"] == id_m:
                        hay_notas = True
                        f.write(
                            f"    - Obs: {n['observaciones']} | Color: {n['color']} | "
                            f"Hemólisis: {n['hemolisis']} | Alerta: {n['alerta_epidemiologica']}\n"
                        )
                if not hay_notas:
                    f.write("    - Sin notas registradas.\n")

                f.write("  Telemetría de Incubadora (MongoDB):\n")
                hay_tel = False
                for t in telemetrias:
                    if t["id_muestra"] == id_m:
                        hay_tel = True
                        f.write(
                            f"    - Temp: {t['temperatura']} °C | CO2: {t['co2']}% | "
                            f"Humedad: {t['humedad']}% | Horas: {t['horas_incubacion']}h\n"
                        )
                if not hay_tel:
                    f.write("    - Sin registros de telemetría.\n")

                f.write("  Archivos Adjuntos (MongoDB):\n")
                hay_arch = False
                for ar in archivos:
                    if ar["id_muestra"] == id_m:
                        hay_arch = True
                        f.write(f"    - {ar['tipo_archivo']}: {ar['ruta_local']} ({ar['metadatos']})\n")
                if not hay_arch:
                    f.write("    - Sin archivos adjuntos.\n")

                f.write("------------------------------------------------------------\n")

        if not tiene_muestras:
            f.write("No se registran muestras asociadas a este paciente.\n")

    print(f"\nInforme clínico TXT generado correctamente: '{nombre_archivo}'")
    return nombre_archivo


def exportar_respaldo_json():
    """Genera un archivo de respaldo completo en formato JSON con las tablas de
    MySQL y las colecciones de MongoDB"""
    lista_pacientes = []
    for p in ver_pacientes():
        lista_pacientes.append({
            "id_paciente": p[0],
            "nombre": p[1],
            "edad": p[2],
            "servicio": p[3]
        })

    lista_muestras = []
    for m in ver_muestras():
        lista_muestras.append({
            "id_muestra": m[0],
            "id_paciente": m[1],
            "tipo_muestra": m[2],
            "microorganismo": m[3],
            "tincion_gram": m[4],
            "fecha": str(m[5])
        })

    lista_antibiogramas = []
    for a in ver_antibiogramas():
        lista_antibiogramas.append({
            "id_antibiograma": a[0],
            "id_muestra": a[1],
            "antibiotico": a[2],
            "familia": a[3],
            "cmi": float(a[4]),
            "interpretacion": a[5]
        })

    respaldo = {
        "fecha_respaldo": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "mysql": {
            "pacientes": lista_pacientes,
            "muestras": lista_muestras,
            "antibiogramas": lista_antibiogramas
        },
        "mongodb": {
            "notas_microbiologia": ver_notas(),
            "archivos_adjuntos": ver_archivos(),
            "telemetria_incubadora": ver_telemetrias()
        }
    }

    nombre_archivo = "respaldo_sigt_lab.json"
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        json.dump(respaldo, f, indent=4, ensure_ascii=False, default=str)

    print(f"\nRespaldo JSON guardado correctamente: '{nombre_archivo}'")
    return nombre_archivo

def exportar_orden_xml():
    """Solicita el ID de una muestra y guarda sus datos junto con los del paciente en 'orden_laboratorio.xml'"""
    muestras = ver_muestras()
    pacientes = ver_pacientes()

    if len(muestras) == 0:
        print("No hay muestras registradas en MySQL")
        return None

    id_muestra = pedir_entero("Ingresa el ID de la muestra para exportar la orden XML: ")
    muestra = buscar_muestra(id_muestra, muestras)

    if not muestra:
        print(f"Error: No se encontró ninguna muestra con ID {id_muestra}")
        return None

    paciente = buscar_paciente(muestra[1], pacientes)
    if paciente:
        nombre_pac = paciente[1]
        servicio = paciente[3]
    else:
        nombre_pac = "Desconocido"
        servicio = "Desconocido"

    nombre_archivo = "orden_laboratorio.xml"
    with open(nombre_archivo, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n')
        f.write("<orden_laboratorio>\n")
        f.write(f"    <id_muestra>{muestra[0]}</id_muestra>\n")
        f.write(f"    <paciente>{nombre_pac}</paciente>\n")
        f.write(f"    <servicio>{servicio}</servicio>\n")
        f.write(f"    <tipo_muestra>{muestra[2]}</tipo_muestra>\n")
        f.write(f"    <microorganismo>{muestra[3]}</microorganismo>\n")
        f.write(f"    <tincion_gram>{muestra[4]}</tincion_gram>\n")
        f.write("</orden_laboratorio>\n")

    print(f"\nOrden de laboratorio XML generada correctamente: '{nombre_archivo}'")
    return nombre_archivo


def leer_archivo_reporte():
    """Lista los archivos de reportes disponibles (.txt, .csv, .json, .xml) en la
    carpeta actual"""
    disponibles = []
    for archivo in os.listdir("."):
        if (
            archivo.endswith(".txt")
            or archivo.endswith(".csv")
            or archivo.endswith(".json")
            or archivo.endswith(".xml")
        ):
            disponibles.append(archivo)

    if len(disponibles) == 0:
        print("No hay archivos de reporte (.txt, .csv, .json, .xml) en la carpeta actual")
        return

    print("\nArchivos de reporte disponibles:")
    for nombre_arch in disponibles:
        print("  -", nombre_arch)

    nombre = pedir_texto("Escribe el nombre exacto del archivo a leer: ")
    if not os.path.exists(nombre):
        print(f"Error: El archivo '{nombre}' no existe")
        return

    try:
        with open(nombre, "r", encoding="utf-8") as f:
            contenido = f.read()
        print(f"\n--- CONTENIDO DE {nombre} ---\n")
        print(contenido)
        print(f"--- FIN DE {nombre} ---")
    except Exception as error:
        print("Error al leer el archivo:", error)


def mostrar_menu_reportes():
    """Menú principal del módulo de Archivos y Reportes"""
    while True:
        try:
            print("\nMENÚ DE ARCHIVOS Y REPORTES - UMBRELLA CORPS\n")
            print("1. Exportar reporte epidemiológico consolidado (CSV)")
            print("2. Generar informe clínico por paciente (TXT)")
            print("3. Exportar respaldo completo de bases de datos (JSON)")
            print("4. Exportar orden de laboratorio (XML)")
            print("5. Leer un archivo de reporte generado (TXT / CSV / JSON / XML)")
            print("6. Volver / Salir")

            opcion = pedir_entero("Selecciona una opción (1-6): ")

            if opcion == 1:
                exportar_reporte_csv()
            elif opcion == 2:
                generar_informe_paciente_txt()
            elif opcion == 3:
                exportar_respaldo_json()
            elif opcion == 4:
                exportar_orden_xml()
            elif opcion == 5:
                leer_archivo_reporte()
            elif opcion == 6:
                print("Saliendo del módulo de archivos y reportes")
                break
            else:
                print("Opción incorrecta. Elige un número entre 1 y 6")
        except Exception as error:
            print("Ocurrió un error en el módulo de reportes:", error)