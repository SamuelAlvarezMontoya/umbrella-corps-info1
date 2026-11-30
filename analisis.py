from validaciones import *
from conexion_mysql import *
from conexion_mongo import *


def buscar_paciente(id_paciente, lista_pacientes):
    """Busca un paciente por su ID dentro de la lista de pacientes de MySQL"""
    for p in lista_pacientes:
        if p[0] == id_paciente:
            return p
    return None


def buscar_muestra(id_muestra, lista_muestras):
    """Busca una muestra por su ID dentro de la lista de muestras de MySQL"""
    for m in lista_muestras:
        if m[0] == id_muestra:
            return m
    return None


def detectar_mdr():
    """Identifica muestras con bacterias multirresistentes (MDR), es decir,
    resistentes a 3 o más familias distintas de antibióticos"""
    pacientes = ver_pacientes()
    muestras = ver_muestras()
    antibiogramas = ver_antibiogramas()

    if len(antibiogramas) == 0:
        print("No hay antibiogramas registrados para analizar MDR")
        return []

    ids_mdr = []
    print("\nALERTA EPIDEMIOLÓGICA: CEPAS MULTIRRESISTENTES (MDR)\n")

    for m in muestras:
        id_muestra = m[0]
        familias_resistentes = []

        for a in antibiogramas:
            if a[1] == id_muestra and a[5].lower() == "resistente":
                familia = a[3]
                if familia not in familias_resistentes:
                    familias_resistentes.append(familia)

        if len(familias_resistentes) >= 3:
            ids_mdr.append(id_muestra)
            paciente = buscar_paciente(m[1], pacientes)
            nombre = paciente[1] if paciente else "Desconocido"
            servicio = paciente[3] if paciente else "Desconocido"

            print(f"Muestra #{id_muestra} | Paciente: {nombre} ({servicio}) | Bacteria: {m[3]}")
            print("Resistente a", len(familias_resistentes), "familias:", ", ".join(familias_resistentes))

    if len(ids_mdr) == 0:
        print("No se detectaron bacterias multirresistentes (resistentes a >= 3 familias)")

    return ids_mdr


def calcular_resistencia_antibioticos():
    """Calcula porcentajes de Sensible, Intermedio y Resistente por cada antibiótico,
    junto con el promedio de CMI"""
    antibiogramas = ver_antibiogramas()
    if len(antibiogramas) == 0:
        print("No hay antibiogramas registrados")
        return []

    lista_antibioticos = []
    for a in antibiogramas:
        if a[2] not in lista_antibioticos:
            lista_antibioticos.append(a[2])

    resumen_resistencia = []
    print("\nPERFIL DE RESISTENCIA POR ANTIBIÓTICO\n")
    print(f"{'Antibiótico':<20} | {'N':>3} | {'% Sens':>7} | {'% Inter':>7} | {'% Resist':>8} | {'CMI Prom':>8}")
    print("-" * 68)

    for ab in lista_antibioticos:
        total = 0
        sensible = 0
        intermedio = 0
        resistente = 0
        suma_cmi = 0.0

        for a in antibiogramas:
            if a[2] == ab:
                total = total + 1
                suma_cmi = suma_cmi + float(a[4])
                estado = a[5].lower()

                if estado == "sensible":
                    sensible = sensible + 1
                elif estado == "intermedio":
                    intermedio = intermedio + 1
                elif estado == "resistente":
                    resistente = resistente + 1

        pct_s = (sensible / total) * 100
        pct_i = (intermedio / total) * 100
        pct_r = (resistente / total) * 100
        cmi_prom = suma_cmi / total

        print(f"{ab:<20} | {total:>3} | {pct_s:>6.1f}% | {pct_i:>6.1f}% | {pct_r:>7.1f}% | {cmi_prom:>8.2f}")
        resumen_resistencia.append([ab, pct_r])

    return resumen_resistencia


def estadisticas_por_servicio():
    """Cuenta cuántas muestras y pruebas resistentes hay en cada servicio hospitalario
    y muestra el total de bacterias Gram Positivo y Gram Negativo"""
    pacientes = ver_pacientes()
    muestras = ver_muestras()
    antibiogramas = ver_antibiogramas()

    if len(muestras) == 0:
        print("No hay muestras registradas para generar estadísticas")
        return []

    lista_servicios = []
    for p in pacientes:
        if p[3] not in lista_servicios:
            lista_servicios.append(p[3])

    resumen_servicios = []
    print("\nESTADÍSTICAS EPIDEMIOLÓGICAS POR SERVICIO\n")

    for servicio in lista_servicios:
        cant_muestras = 0
        cant_resistentes = 0

        for m in muestras:
            paciente = buscar_paciente(m[1], pacientes)
            if paciente and paciente[3] == servicio:
                cant_muestras = cant_muestras + 1

                for a in antibiogramas:
                    if a[1] == m[0] and a[5].lower() == "resistente":
                        cant_resistentes = cant_resistentes + 1

        print(f"Servicio: {servicio:<16} | Muestras: {cant_muestras:>3} | Pruebas Resistentes: {cant_resistentes:>3}")
        resumen_servicios.append([servicio, cant_muestras])

    gram_pos = 0
    gram_neg = 0
    for m in muestras:
        if m[4] == "Positivo":
            gram_pos = gram_pos + 1
        elif m[4] == "Negativo":
            gram_neg = gram_neg + 1

    print("\nDistribución por Tinción de Gram:")
    print(f"Gram Positivo: {gram_pos} | Gram Negativo: {gram_neg}")

    return resumen_servicios


def analizar_mongo_telemetria_y_alertas():
    """Calcula promedios de temperatura, CO2, humedad y horas de incubación de las
    incubadoras, clasifica la velocidad de crecimiento de cada muestra según sus
    horas de incubación y muestra las alertas epidemiológicas activas en MongoDB"""
    telemetrias = ver_telemetrias()
    notas = ver_notas()

    print("\nANÁLISIS DE TELEMETRÍA DE INCUBADORAS (MongoDB)\n")
    if len(telemetrias) == 0:
        print("No hay registros de telemetría en MongoDB")
    else:
        suma_temp = 0.0
        suma_co2 = 0.0
        suma_hum = 0.0
        suma_horas = 0.0
        fuera_rango = 0

        for t in telemetrias:
            temp = float(t["temperatura"])
            horas = float(t["horas_incubacion"])
            suma_temp = suma_temp + temp
            suma_co2 = suma_co2 + float(t["co2"])
            suma_hum = suma_hum + float(t["humedad"])
            suma_horas = suma_horas + horas

            if temp < 35.0 or temp > 38.0:
                fuera_rango = fuera_rango + 1

        total = len(telemetrias)
        print(f"Total de lecturas analizadas: {total}")
        print(f"Temperatura promedio: {suma_temp / total:.2f} °C")
        print(f"CO2 promedio: {suma_co2 / total:.2f} %")
        print(f"Humedad promedio: {suma_hum / total:.2f} %")
        print(f"Horas de incubación promedio: {suma_horas / total:.2f} h")

        if fuera_rango > 0:
            print(f"Aviso: {fuera_rango} lectura(s) fuera del rango estándar (35-38 °C)")

        print("\nVELOCIDAD DE CRECIMIENTO POR MUESTRA:")
        for t in telemetrias:
            horas = float(t["horas_incubacion"])
            if horas < 18:
                velocidad = "Crecimiento rápido"
            elif horas <= 36:
                velocidad = "Crecimiento normal"
            else:
                velocidad = "Crecimiento lento"

            print(f"   Muestra #{t['id_muestra']} | {horas:.1f} h -> {velocidad}")

    print("\nALERTAS EPIDEMIOLÓGICAS EN NOTAS MICROSCÓPICAS (MongoDB)\n")
    hay_alertas = False
    for n in notas:
        alerta = str(n["alerta_epidemiologica"]).strip()
        if alerta != "" and alerta.lower() != "ninguna":
            hay_alertas = True
            print(f"Nota #{n['id_nota']} | Muestra #{n['id_muestra']} | Alerta: {alerta} | Obs: {n['observaciones']}")

    if not hay_alertas:
        print("No hay alertas epidemiológicas activas en las notas microscópicas")


def graficar_reporte_epidemiologico():
    """Imprime gráficas de barras simples usando '#' para mostrar
    la resistencia por antibiótico y las muestras por servicio hospitalario"""
    resumen_ab = calcular_resistencia_antibioticos()
    resumen_serv = estadisticas_por_servicio()

    if len(resumen_ab) == 0 and len(resumen_serv) == 0:
        print("No hay datos suficientes para graficar")
        return

    print("\nGRÁFICA DE RESISTENCIA POR ANTIBIÓTICO (cada '#' = 4%)\n")
    for fila in resumen_ab:
        ab = fila[0]
        pct_r = fila[1]
        barra = "#" * int(pct_r / 4)
        print(f"{ab:<20} | {barra:<25} {pct_r:>5.1f}%")

    print("\nGRÁFICA DE MUESTRAS POR SERVICIO (cada '#' = 1 muestra)\n")
    for fila in resumen_serv:
        servicio = fila[0]
        cantidad = fila[1]
        barra = "#" * cantidad
        print(f"{servicio:<20} | {barra} ({cantidad})")


def mostrar_menu_analisis():
    """Menú principal del módulo de Análisis Epidemiológico (SIGT-LAB)"""
    while True:
        try:
            print("\nMENÚ DE ANÁLISIS EPIDEMIOLÓGICO - UMBRELLA CORPS\n")
            print("1. Detectar bacterias multirresistentes (MDR)")
            print("2. Ver tasas de resistencia por antibiótico")
            print("3. Ver estadísticas por servicio hospitalario y Gram")
            print("4. Analizar telemetría de incubadoras y alertas (MongoDB)")
            print("5. Ver gráficas epidemiológicas en consola")
            print("6. Volver / Salir")

            opcion = pedir_entero("Selecciona una opción (1-6): ")

            if opcion == 1:
                detectar_mdr()
            elif opcion == 2:
                calcular_resistencia_antibioticos()
            elif opcion == 3:
                estadisticas_por_servicio()
            elif opcion == 4:
                analizar_mongo_telemetria_y_alertas()
            elif opcion == 5:
                graficar_reporte_epidemiologico()
            elif opcion == 6:
                print("Saliendo del módulo de análisis...")
                break
            else:
                print("Opción incorrecta. Elige un número entre 1 y 6")
        except Exception as error:
            print("Ocurrió un error en el módulo de análisis:", error)