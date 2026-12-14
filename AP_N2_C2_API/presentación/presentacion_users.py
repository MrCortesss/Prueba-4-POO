"""Interfaz de usuario para las operaciones disponibles sobre users."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_users import (
    get_users,
    get_user_by_id,
    post_users,
    update_user,
    delete_user
)   


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_user():
    """Solicita un ID de usuario dentro del rango disponible."""
    while True:
        id_user = _solicitar_entero('Ingrese ID del usuario [1-10]: ')
        if 1 <= id_user <= 10:
            return id_user
        print('El ID del usuario debe estar entre 1 y 10.')


def obtener_users():
    """Consulta los usuarios en negocio y los muestra en una tabla."""
    tabla_users = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_users = get_users(tabla_users)

    if len(tabla_users.rows) > 0:
        print(tabla_users)


def obtener_user_por_id():
    """Solicita un ID y muestra el usuario correspondiente."""
    id_user = _solicitar_id_user()
    user = get_user_by_id(id_user)
    if user is None:
        return

    tabla_user = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_user.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Ciudad', 'Teléfono', 'Empresa']
    ciudad = user.get('address', {}).get('city', '')
    empresa = user.get('company', {}).get('name', '')
    tabla_user.add_row([
        user['id'],
        user['name'],
        user['username'],
        user['email'],
        ciudad,
        user['phone'],
        empresa
    ])
    print(tabla_user)


def crear_user():
    """Solicita los datos requeridos y crea un usuario."""
    nombre = input('Nombre completo: ')
    usuario = input('Nombre de usuario: ')
    email = input('Email: ')
    ciudad = input('Ciudad: ')
    telefono = input('Teléfono: ')
    sitio_web = input('Sitio web: ')
    empresa = input('Nombre de la empresa: ')

    post_users(nombre, usuario, email, ciudad, telefono, sitio_web, empresa)


def actualizar_user():
    """Solicita los datos de un usuario y actualiza sus campos."""
    id_user = _solicitar_id_user()
    nombre = input('Nuevo nombre completo: ')
    usuario = input('Nuevo nombre de usuario: ')
    email = input('Nuevo email: ')
    ciudad = input('Nueva ciudad: ')
    telefono = input('Nuevo teléfono: ')
    sitio_web = input('Nuevo sitio web: ')
    empresa = input('Nuevo nombre de la empresa: ')

    update_user(id_user, nombre, usuario, email, ciudad, telefono, sitio_web, empresa)


def eliminar_user():
    """Solicita el ID de un usuario y lo elimina."""
    id_user = _solicitar_entero('Ingrese ID del usuario: ')
    delete_user(id_user)