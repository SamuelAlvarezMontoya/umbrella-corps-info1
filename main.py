# Integrantes: Samuel Álvarez, Hans Cardeño y Juan Pablo Villota

from datetime import datetime
from validaciones import *
from conexion_mysql import *
from menu_admin import *
from menu_bacteriologo import *


def registrar_log(usuario, rol, estado):
    """Registra cada intento de inicio de sesión con fecha y hora en usuarios_credenciales.csv"""
    try:
        fecha = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        archivo = open("usuarios_credenciales.csv", "a", encoding="utf-8")
        archivo.write(f"\nLOG,{usuario},{rol},{estado} - {fecha}")
        archivo.close()
    except Exception as error:
        print("Aviso: No se pudo guardar el log:", error)


def validar_usuario_csv(usuario_buscado, clave_buscada):
    """Busca el usuario y la contraseña en usuarios_credenciales.csv y devuelve su rol"""
    try:
        archivo = open("usuarios_credenciales.csv", "r", encoding="utf-8")
        lineas = archivo.readlines()
        archivo.close()

        for linea in lineas:
            datos = linea.strip().split(",")
            if len(datos) >= 3:
                if datos[0] != "usuario" and datos[0] != "LOG":
                    if datos[0] == usuario_buscado and datos[1] == clave_buscada:
                        return datos[2]
    except Exception as error:
        print("Error al leer usuarios_credenciales.csv:", error)

    return None


def verificar_rol_mysql(usuario_buscado, rol):
    """Comprueba en MySQL que el usuario exista en la tabla de administradores o usuarios"""
    try:
        if rol.lower() == "administrador":
            lista_admins = ver_administradores()
            for admin in lista_admins:
                if admin[2] == usuario_buscado:
                    return True
        elif rol.lower() in ["bacteriologo", "bacteriólogo"]:
            lista_usuarios = ver_usuarios()
            for user in lista_usuarios:
                if user[2] == usuario_buscado:
                    return True
    except Exception as error:
        print("Error al verificar rol en MySQL:", error)

    return False


def main():
    """Controla el inicio de sesión y abre el menú de Administrador o Bacteriólogo según el rol"""
    crear_tablas_mysql()

    while True:
        try:
            print("\n--- SISTEMA UMBRELLA CORPS ---\n")
            print("1. Iniciar sesión")
            print("2. Salir")

            opcion = pedir_entero("Elige una opción (1-2): ")

            if opcion == 1:
                usuario = pedir_texto("Usuario: ")
                clave = pedir_texto("Contraseña: ")

                rol = validar_usuario_csv(usuario, clave)

                if rol is not None and verificar_rol_mysql(usuario, rol):
                    print(f"\nBienvenido {usuario} | Rol: {rol}")
                    registrar_log(usuario, rol, "EXITOSO")

                    if rol.lower() == "administrador":
                        mostrar_menu_admin()
                    else:
                        mostrar_menu_bacteriologo()
                else:
                    print("Usuario, contraseña o rol incorrectos.")
                    registrar_log(usuario, "Desconocido", "FALLIDO")

            elif opcion == 2:
                print("Cerrando el sistema...")
                break
            else:
                print("Opción no válida. Elige 1 o 2.")
        except Exception as error:
            print("Ocurrió un error en el sistema:", error)


main()