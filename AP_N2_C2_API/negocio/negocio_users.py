"""Operaciones de negocio para el recurso users de JSONPlaceholder."""

import requests
from prettytable import PrettyTable

from auxiliares.urls import users_url


def _respuesta_exitosa(respuesta):
    """Indica si el código HTTP corresponde a una respuesta exitosa."""
    return 200 <= respuesta.status_code < 300


def get_users(tabla: PrettyTable):
    """Carga los usuarios en la tabla recibida y la devuelve."""
    respuesta = requests.get(users_url)

    if _respuesta_exitosa(respuesta) and respuesta.content:
        tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Ciudad', 'Teléfono', 'Empresa']
        tabla.max_width = {
            'Id': 6,
            'Nombre': 22,
            'Usuario': 16,
            'Email': 25,
            'Ciudad': 18,
            'Teléfono': 20,
            'Empresa': 22
        }

        for user in respuesta.json():
            ciudad = user.get('address', {}).get('city', '')
            empresa = user.get('company', {}).get('name', '')
            tabla.add_row([
                user['id'],
                user['name'],
                user['username'],
                user['email'],
                ciudad,
                user['phone'],
                empresa
            ])
    elif _respuesta_exitosa(respuesta):
        print('La API no devolvió usuarios.')
    else:
        print('No se pudieron obtener los usuarios.')

    return tabla


def get_user_by_id(user_id):
    """Obtiene y devuelve un usuario por su ID."""
    respuesta = requests.get(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta) and respuesta.content:
        return respuesta.json()
    if _respuesta_exitosa(respuesta):
        print(f'La API no devolvió el usuario {user_id}.')
    else:
        print(f'No se pudo obtener el usuario {user_id}.')

    return None


def post_users(name, username, email, city, phone, website, company_name):
    """Crea un usuario con la estructura de JSONPlaceholder."""
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': {
            'street': '',
            'suite': '',
            'city': city,
            'zipcode': '',
            'geo': {'lat': '0', 'lng': '0'}
        },
        'phone': phone,
        'website': website,
        'company': {
            'name': company_name,
            'catchPhrase': '',
            'bs': ''
        }
    }
    respuesta = requests.post(users_url, json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario creado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo crear el usuario.')


def update_user(user_id, name, username, email, city, phone, website, company_name):
    """Actualiza los datos de un usuario existente."""
    user = {
        'name': name,
        'username': username,
        'email': email,
        'address': {
            'street': '',
            'suite': '',
            'city': city,
            'zipcode': '',
            'geo': {'lat': '0', 'lng': '0'}
        },
        'phone': phone,
        'website': website,
        'company': {
            'name': company_name,
            'catchPhrase': '',
            'bs': ''
        }
    }
    respuesta = requests.put(f'{users_url}/{user_id}', json=user)

    if _respuesta_exitosa(respuesta):
        print('Usuario actualizado con éxito:')
        if respuesta.content:
            print(f'Info del usuario: {respuesta.json()}')
    else:
        print('No se pudo actualizar el usuario.')


def delete_user(user_id):
    """Elimina el usuario indicado por su ID."""
    respuesta = requests.delete(f'{users_url}/{user_id}')

    if _respuesta_exitosa(respuesta):
        print(f'Usuario {user_id} eliminado con éxito.')
    else:
        print('No se pudo eliminar el usuario.')