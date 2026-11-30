# Integrantes: Samuel Álvarez, Hans Cardeño, Juan Pablo Villota

from validaciones import *
from conexion_mysql import *
from conexion_mongo import *
from analisis import *
from archivos_reportes import *


def seleccionar_servicio():
    """Muestra las opciones de servicio hospitalario y solicita elegir 
    Variables:
        opcion (int): Número elegido por el usuario (1 a 3)
    Retorno:
        str: Nombre del servicio hospitalario ('UCI', 'Urgencias' o 'Hospitalización')"""
    while True:
        print("Servicios disponibles: 1. UCI | 2. Urgencias | 3. Hospitalización")
        opcion = pedir_entero("Elige el servicio (1-3): ")
        if opcion == 1:
            return "UCI"
        elif opcion == 2:
            return "Urgencias"
        elif opcion == 3:
            return "Hospitalización"
        else:
            print("Error: Opción no válida. Elija 1, 2 o 3")


def seleccionar_tipo_muestra():
    """Muestra los tipos de muestra clínica
    Variables:
        opcion (int): Número elegido por el usuario (1 a 4)
    Retorno:
        str: Tipo de muestra ('Sangre/Hemocultivo', 'Orina', 'Esputo' o 'LCR')"""
    while True:
        print("Tipos de muestra: 1. Sangre/Hemocultivo | 2. Orina | 3. Esputo | 4. LCR")
        opcion = pedir_entero("Elige el tipo de muestra (1-4): ")
        if opcion == 1:
            return "Sangre/Hemocultivo"
        elif opcion == 2:
            return "Orina"
        elif opcion == 3:
            return "Esputo"
        elif opcion == 4:
            return "LCR"
        else:
            print("Error: Opción no válida. Elija un número entre 1 y 4")


def seleccionar_gram():
    """Solicita al usuario seleccionar el resultado de la tinción de Gram
    Variables:
        opcion (int): Número elegido por el usuario (1 o 2)
    Retorno:
        str: Resultado de la tinción ('Positivo' o 'Negativo')"""
    while True:
        opcion = pedir_entero("Tinción de Gram (1 = Positivo, 2 = Negativo): ")
        if opcion == 1:
            return "Positivo"
        elif opcion == 2:
            return "Negativo"
        else:
            print("Error: Elija 1 para Positivo o 2 para Negativo")


def gestionar_pacientes():
    """Submenú CRUD para registrar, consultar, modificar y eliminar pacientes en MySQL
    Variables:
        opcion (int): Opción elegida en el submenú (1-5)
        nombre (str): Nombre completo del paciente
        edad (int): Edad del paciente en años
        servicio (str): Servicio hospitalario del paciente
        id_paciente (int): Identificador único del paciente en MySQL
    Retorno:
        None"""
    while True:
        try:
            print("\nGESTIÓN DE PACIENTES (MySQL)\n")
            print("1. Registrar paciente")
            print("2. Ver pacientes")
            print("3. Modificar paciente")
            print("4. Eliminar paciente")
            print("5. Volver al menú anterior")

            opcion = pedir_entero("Elige una opción (1-5): ")

            if opcion == 1:
                nombre = pedir_letras("Nombre completo del paciente: ")
                edad = pedir_entero("Edad del paciente: ")
                servicio = seleccionar_servicio()
                if crear_paciente(nombre, edad, servicio):
                    print("Paciente registrado correctamente.")

            elif opcion == 2:
                lista = ver_pacientes()
                if len(lista) == 0:
                    print("No hay pacientes registrados.")
                else:
                    print("\nLista de Pacientes:")
                    for p in lista:
                        print(f"ID: {p[0]} | Nombre: {p[1]} | Edad: {p[2]} | Servicio: {p[3]}")

            elif opcion == 3:
                id_paciente = pedir_entero("ID del paciente a modificar: ")
                nuevo_nombre = pedir_letras("Nuevo nombre completo: ")
                nueva_edad = pedir_entero("Nueva edad: ")
                nuevo_servicio = seleccionar_servicio()
                if modificar_paciente(id_paciente, nuevo_nombre, nueva_edad, nuevo_servicio):
                    print("Paciente modificado correctamente.")

            elif opcion == 4:
                id_paciente = pedir_entero("ID del paciente a eliminar: ")
                if eliminar_paciente(id_paciente):
                    print("Paciente eliminado correctamente.")

            elif opcion == 5:
                break
            else:
                print("Opción no válida. Elige un número entre 1 y 5.")
        except Exception as error:
            print("Ocurrió un error en gestión de pacientes:", error)


def gestionar_muestras_bacteriologo():
    """Submenú CRUD para registrar, consultar, modificar y eliminar muestras y cultivos en MySQL
    Variables:
        opcion (int): Opción elegida en el submenú (1-5).
        id_paciente (int): ID del paciente asociado a la muestra.
        tipo_muestra (str): Tipo de muestra clínica.
        microorganismo (str): Nombre de la bacteria o microorganismo aislado.
        tincion_gram (str): Clasificación Gram ('Positivo' o 'Negativo').
        fecha (str): Fecha de aislamiento en formato AAAA-MM-DD.
        id_muestra (int): Identificador único de la muestra en MySQL.
    Retorno:
        None"""
    while True:
        try:
            print("\nGESTIÓN DE MUESTRAS Y CULTIVOS (MySQL)\n")
            print("1. Registrar muestra / cultivo")
            print("2. Ver muestras / cultivos")
            print("3. Modificar muestra / cultivo")
            print("4. Eliminar muestra / cultivo")
            print("5. Volver al menú anterior")

            opcion = pedir_entero("Elige una opción (1-5): ")

            if opcion == 1:
                id_paciente = pedir_entero("ID del paciente: ")
                tipo_muestra = seleccionar_tipo_muestra()
                microorganismo = pedir_letras("Microorganismo aislado (ej: Staphylococcus aureus): ")
                tincion_gram = seleccionar_gram()
                fecha = pedir_fecha("Fecha de aislamiento (AAAA-MM-DD): ")
                if crear_muestra(id_paciente, tipo_muestra, microorganismo, tincion_gram, fecha):
                    print("Muestra y cultivo registrados correctamente.")

            elif opcion == 2:
                lista = ver_muestras()
                if len(lista) == 0:
                    print("No hay muestras registradas.")
                else:
                    print("\nLista de Muestras y Cultivos:")
                    for m in lista:
                        print(f"ID Muestra: {m[0]} | ID Paciente: {m[1]} | Tipo: {m[2]} | Bacteria: {m[3]} | Gram: {m[4]} | Fecha: {m[5]}")

            elif opcion == 3:
                id_muestra = pedir_entero("ID de la muestra a modificar: ")
                nuevo_tipo = seleccionar_tipo_muestra()
                nuevo_micro = pedir_letras("Nuevo microorganismo aislado: ")
                nueva_tincion = seleccionar_gram()
                nueva_fecha = pedir_fecha("Nueva fecha de aislamiento (AAAA-MM-DD): ")
                if modificar_muestra(id_muestra, nuevo_tipo, nuevo_micro, nueva_tincion, nueva_fecha):
                    print("Muestra modificada correctamente.")

            elif opcion == 4:
                id_muestra = pedir_entero("ID de la muestra a eliminar: ")
                if eliminar_muestra(id_muestra):
                    print("Muestra eliminada correctamente.")

            elif opcion == 5:
                break
            else:
                print("Opción no válida. Elige un número entre 1 y 5.")
        except Exception as error:
            print("Ocurrió un error en gestión de muestras:", error)


def gestionar_antibiogramas():
    """Submenú CRUD para gestionar antibiogramas en MySQL y mostrar la interpretación automática de la CMI
    Variables:
        opcion (int): Opción elegida en el submenú (1-5)
        id_muestra (int): ID de la muestra analizada
        antibiotico (str): Nombre del antibiótico probado
        familia (str): Familia farmacológica del antibiótico
        cmi (float): Concentración Mínima Inhibitoria en ug/mL
        interpretacion (str): Clasificación automática ('Sensible', 'Intermedio' o 'Resistente')
        id_antibiograma (int): Identificador único del antibiograma en MySQL
    Retorno:
        None"""
    while True:
        try:
            print("\nGESTIÓN DE ANTIBIOGRAMAS - CMI (MySQL)\n")
            print("1. Registrar antibiograma")
            print("2. Ver antibiogramas")
            print("3. Modificar antibiograma")
            print("4. Eliminar antibiograma")
            print("5. Volver al menú anterior")

            opcion = pedir_entero("Elige una opción (1-5): ")

            if opcion == 1:
                id_muestra = pedir_entero("ID de la muestra asociada: ")
                antibiotico = pedir_texto("Antibiótico probado (ej: Meropenem): ")
                familia = pedir_texto("Familia del antibiótico (ej: Carbapenémicos): ")
                cmi = pedir_decimal("Valor de CMI en ug/mL (ej: 0.5 o 8.0): ")
                interpretacion = interpretar_cmi(cmi)
                if crear_antibiograma(id_muestra, antibiotico, familia, cmi):
                    print(f"Antibiograma registrado. Interpretación automática de la CMI: {interpretacion}")

            elif opcion == 2:
                lista = ver_antibiogramas()
                if len(lista) == 0:
                    print("No hay antibiogramas registrados.")
                else:
                    print("\nLista de Antibiogramas:")
                    for a in lista:
                        print(f"ID: {a[0]} | ID Muestra: {a[1]} | Antibiótico: {a[2]} | Familia: {a[3]} | CMI: {a[4]} ug/mL | Resultado: {a[5]}")

            elif opcion == 3:
                id_antibiograma = pedir_entero("ID del antibiograma a modificar: ")
                nuevo_antibiotico = pedir_texto("Nuevo antibiótico: ")
                nueva_familia = pedir_texto("Nueva familia del antibiótico: ")
                nuevo_cmi = pedir_decimal("Nuevo valor de CMI en ug/mL: ")
                nueva_interpretacion = interpretar_cmi(nuevo_cmi)
                if modificar_antibiograma(id_antibiograma, nuevo_antibiotico, nueva_familia, nuevo_cmi):
                    print(f"Antibiograma modificado. Nueva interpretación automática: {nueva_interpretacion}")

            elif opcion == 4:
                id_antibiograma = pedir_entero("ID del antibiograma a eliminar: ")
                if eliminar_antibiograma(id_antibiograma):
                    print("Antibiograma eliminado correctamente.")

            elif opcion == 5:
                break
            else:
                print("Opción no válida. Elige un número entre 1 y 5.")
        except Exception as error:
            print("Ocurrió un error en gestión de antibiogramas:", error)


def gestionar_notas_microbiologia():
    """Submenú CRUD para gestionar observaciones microscópicas cualitativas en MongoDB (notas_microbiologia)
    Variables:
        opcion (int): Opción elegida en el submenú (1-5)
        id_muestra (int): ID de la muestra asociada
        observaciones (str): Descripción morfológica al microscopio
        color (str): Color de la colonia observada
        hemolisis (str): Tipo de hemólisis (ej: Beta-hemolítico)
        borde (str): Tipo de borde de la colonia
        olor (str): Olor característico del cultivo
        incubacion (str): Condiciones de incubación registradas
        alerta (str): Etiqueta o alerta epidemiológica asociada
        id_nota (int): Identificador único de la nota en MongoDB
    Retorno:
        None"""
    while True:
        try:
            print("\nGESTIÓN DE NOTAS MICROSCÓPICAS (MongoDB)\n")
            print("1. Crear nota microscópica")
            print("2. Ver notas microscópicas")
            print("3. Modificar nota microscópica")
            print("4. Eliminar nota microscópica")
            print("5. Volver al menú anterior")

            opcion = pedir_entero("Elige una opción (1-5): ")

            if opcion == 1:
                id_muestra = pedir_entero("ID de la muestra asociada: ")
                observaciones = pedir_texto("Observaciones morfológicas: ")
                color = pedir_texto("Color de la colonia: ")
                hemolisis = pedir_texto("Tipo de hemólisis (ej: Alfa, Beta, Gamma): ")
                borde = pedir_texto("Borde de la colonia (ej: Entero, Irregular): ")
                olor = pedir_texto("Olor característico: ")
                incubacion = pedir_texto("Condiciones de incubación (ej: 37 C, Aerobio, 24h): ")
                alerta = pedir_texto("Etiqueta / alerta epidemiológica (ej: Ninguna, UCI, MDR): ")
                if crear_nota(id_muestra, observaciones, color, hemolisis, borde, olor, incubacion, alerta):
                    print("Nota microscópica guardada en MongoDB")

            elif opcion == 2:
                lista = ver_notas()
                if len(lista) == 0:
                    print("No hay notas microscópicas registradas.")
                else:
                    print("\nLista de Notas Microscópicas:")
                    for doc in lista:
                        print(
                            f"ID Nota: {doc.get('id_nota')} | Muestra: {doc.get('id_muestra')} | "
                            f"Obs: {doc.get('observaciones')} | Color: {doc.get('color')} | "
                            f"Hemólisis: {doc.get('hemolisis')} | Borde: {doc.get('borde')} | "
                            f"Olor: {doc.get('olor')} | Incubación: {doc.get('condiciones_incubacion')} | "
                            f"Alerta: {doc.get('alerta_epidemiologica')}"
                        )

            elif opcion == 3:
                id_nota = pedir_entero("ID de la nota a modificar: ")
                nuevas_obs = pedir_texto("Nuevas observaciones morfológicas: ")
                nueva_alerta = pedir_texto("Nueva etiqueta / alerta epidemiológica: ")
                if modificar_nota(id_nota, nuevas_obs, nueva_alerta):
                    print("Nota microscópica modificada correctamente")

            elif opcion == 4:
                id_nota = pedir_entero("ID de la nota a eliminar: ")
                if eliminar_nota(id_nota):
                    print("Nota microscópica eliminada correctamente")

            elif opcion == 5:
                break
            else:
                print("Opción no válida. Elige un número entre 1 y 5.")
        except Exception as error:
            print("Ocurrió un error en gestión de notas microscópicas:", error)


def gestionar_archivos_adjuntos():
    """
    Submenú CRUD para gestionar fotografías de tinción de Gram, placas o MALDI-TOF en MongoDB (archivos_adjuntos).

    Variables:
        opcion (int): Opción elegida en el submenú (1-5).
        id_muestra (int): ID de la muestra asociada.
        tipo_archivo (str): Tipo de evidencia (Tinción Gram, Placa, MALDI-TOF).
        ruta_local (str): Ruta local de la imagen o archivo.
        metadatos (str): Información técnica (resolución, aumento, microscopio).
        id_archivo (int): Identificador único del archivo en MongoDB.
    Retorno:
        None
    """
    while True:
        try:
            print("\nGESTIÓN DE FOTOS Y ARCHIVOS ADJUNTOS (MongoDB)\n")
            print("1. Registrar archivo adjunto")
            print("2. Ver archivos adjuntos")
            print("3. Modificar archivo adjunto")
            print("4. Eliminar archivo adjunto")
            print("5. Volver al menú anterior")

            opcion = pedir_entero("Elige una opción (1-5): ")

            if opcion == 1:
                id_muestra = pedir_entero("ID de la muestra asociada: ")
                tipo_archivo = pedir_texto("Tipo de archivo (Tinción Gram, Placa Petri, MALDI-TOF): ")
                ruta_local = pedir_texto("Ruta local del archivo (ej: imagenes/gram_01.jpg): ")
                metadatos = pedir_texto("Metadatos (ej: 1920x1080, 100x, MIC-BIO-03): ")
                if crear_archivo(id_muestra, tipo_archivo, ruta_local, metadatos):
                    print("Archivo adjunto registrado en MongoDB.")

            elif opcion == 2:
                lista = ver_archivos()
                if len(lista) == 0:
                    print("No hay archivos adjuntos registrados.")
                else:
                    print("\nLista de Archivos Adjuntos:")
                    for doc in lista:
                        print(
                            f"ID: {doc.get('id_archivo')} | Muestra: {doc.get('id_muestra')} | "
                            f"Tipo: {doc.get('tipo_archivo')} | Ruta: {doc.get('ruta_local')} | "
                            f"Metadatos: {doc.get('metadatos')}"
                        )

            elif opcion == 3:
                id_archivo = pedir_entero("ID del archivo a modificar: ")
                nueva_ruta = pedir_texto("Nueva ruta local: ")
                nuevos_metadatos = pedir_texto("Nuevos metadatos: ")
                if modificar_archivo(id_archivo, nueva_ruta, nuevos_metadatos):
                    print("Archivo adjunto modificado correctamente.")

            elif opcion == 4:
                id_archivo = pedir_entero("ID del archivo a eliminar: ")
                if eliminar_archivo(id_archivo):
                    print("Archivo adjunto eliminado correctamente.")

            elif opcion == 5:
                break
            else:
                print("Opción no válida. Elige un número entre 1 y 5.")
        except Exception as error:
            print("Ocurrió un error en gestión de archivos adjuntos:", error)


def gestionar_telemetria():
    """
    Submenú CRUD para gestionar lecturas de telemetría de incubadoras en MongoDB (telemetria_incubadora).

    Variables:
        opcion (int): Opción elegida en el submenú (1-5).
        id_muestra (int): ID de la muestra incubada.
        temperatura (float): Temperatura de la incubadora en grados Celsius (°C).
        co2 (float): Porcentaje de CO2 (%).
        humedad (float): Porcentaje de humedad relativa (%).
        horas_incubacion (int): Tiempo de incubación en horas.
        id_telemetria (int): Identificador único del registro en MongoDB.
    Retorno:
        None
    """
    while True:
        try:
            print("\nGESTIÓN DE TELEMETRÍA DE INCUBADORAS (MongoDB)\n")
            print("1. Registrar telemetría")
            print("2. Ver telemetrías")
            print("3. Modificar telemetría")
            print("4. Eliminar telemetría")
            print("5. Volver al menú anterior")

            opcion = pedir_entero("Elige una opción (1-5): ")

            if opcion == 1:
                id_muestra = pedir_entero("ID de la muestra incubada: ")
                temperatura = pedir_decimal("Temperatura en °C (ej: 37.0): ")
                co2 = pedir_decimal("Nivel de CO2 en % (ej: 5.0): ")
                humedad = pedir_decimal("Humedad relativa en % (ej: 85.0): ")
                horas_incubacion = pedir_entero("Tiempo de incubación en horas (ej: 24): ")
                if crear_telemetria(id_muestra, temperatura, co2, humedad, horas_incubacion):
                    print("Telemetría registrada en MongoDB.")

            elif opcion == 2:
                lista = ver_telemetrias()
                if len(lista) == 0:
                    print("No hay registros de telemetría.")
                else:
                    print("\nLista de Telemetría de Incubadoras:")
                    for doc in lista:
                        print(
                            f"ID: {doc.get('id_telemetria')} | Muestra: {doc.get('id_muestra')} | "
                            f"Temp: {doc.get('temperatura')} °C | CO2: {doc.get('co2')}% | "
                            f"Humedad: {doc.get('humedad')}% | Horas: {doc.get('horas_incubacion')}h"
                        )

            elif opcion == 3:
                id_telemetria = pedir_entero("ID de la telemetría a modificar: ")
                nueva_temp = pedir_decimal("Nueva temperatura en °C: ")
                nuevo_co2 = pedir_decimal("Nuevo nivel de CO2 en %: ")
                nueva_humedad = pedir_decimal("Nueva humedad en %: ")
                nuevas_horas = pedir_entero("Nuevas horas de incubación: ")
                if modificar_telemetria(id_telemetria, nueva_temp, nuevo_co2, nueva_humedad, nuevas_horas):
                    print("Telemetría modificada correctamente.")

            elif opcion == 4:
                id_telemetria = pedir_entero("ID de la telemetría a eliminar: ")
                if eliminar_telemetria(id_telemetria):
                    print("Telemetría eliminada correctamente.")

            elif opcion == 5:
                break
            else:
                print("Opción no válida. Elige un número entre 1 y 5.")
        except Exception as error:
            print("Ocurrió un error en gestión de telemetría:", error)


def mostrar_menu_bacteriologo():
    """
    Menú principal del Bacteriólogo/Analista de Umbrella Corps (SIGT-LAB).
    Variables:
        opcion (int): Opción seleccionada por el bacteriólogo (1-9).
    Retorna:
        None
    """
    while True:
        try:
            print("\nMENÚ BACTERIÓLOGO - UMBRELLA CORPS\n")
            print("1. Gestionar Pacientes (MySQL)")
            print("2. Gestionar Muestras y Cultivos (MySQL)")
            print("3. Gestionar Antibiogramas / CMI (MySQL)")
            print("4. Gestionar Notas Microscópicas (MongoDB)")
            print("5. Gestionar Fotos y Archivos Adjuntos (MongoDB)")
            print("6. Gestionar Telemetría de Incubadoras (MongoDB)")
            print("7. Análisis Epidemiológico y Alertas MDR")
            print("8. Archivos y Reportes (CSV / TXT / JSON / XML)")
            print("9. Cerrar sesión")

            opcion = pedir_entero("Selecciona una opción (1-9): ")

            if opcion == 1:
                gestionar_pacientes()
            elif opcion == 2:
                gestionar_muestras_bacteriologo()
            elif opcion == 3:
                gestionar_antibiogramas()
            elif opcion == 4:
                gestionar_notas_microbiologia()
            elif opcion == 5:
                gestionar_archivos_adjuntos()
            elif opcion == 6:
                gestionar_telemetria()
            elif opcion == 7:
                mostrar_menu_analisis()
            elif opcion == 8:
                mostrar_menu_reportes()
            elif opcion == 9:
                print("Cerrando sesión del Bacteriólogo...")
                break
            else:
                print("Opción incorrecta. Elige un número entre 1 y 9.")
        except Exception as error:
            print("Ocurrió un error en el menú del bacteriólogo:", error)