"""Interfaz de usuario para las operaciones disponibles sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from negocio.negocio_photos import (
    get_photos,
    get_photo_by_id,
    post_photos,
    update_photo,
    delete_photo
)


def _solicitar_entero(mensaje):
    """Solicita un entero y repite la entrada mientras no sea válido."""
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print('Ingrese un número entero válido.')


def _solicitar_id_photo():
    """Solicita un ID de foto dentro del rango disponible."""
    while True:
        id_photo = _solicitar_entero('Ingrese ID de la foto [1-5000]: ')
        if 1 <= id_photo <= 5000:
            return id_photo
        print('El ID de la foto debe estar entre 1 y 5000.')


def obtener_photos():
    """Consulta las fotos en negocio y las muestra en una tabla."""
    tabla_photos = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photos = get_photos(tabla_photos)

    if len(tabla_photos.rows) > 0:
        print(tabla_photos)


def obtener_photo_por_id():
    """Solicita un ID y muestra la foto correspondiente."""
    id_photo = _solicitar_id_photo()
    photo = get_photo_by_id(id_photo)
    if photo is None:
        return

    tabla_photo = PrettyTable(hrules=HRuleStyle.ALL)
    tabla_photo.field_names = ['Id', 'Id Álbum', 'Título', 'URL', 'Miniatura']
    tabla_photo.add_row([
        photo['id'],
        photo['albumId'],
        photo['title'],
        photo['url'],
        photo['thumbnailUrl']
    ])
    print(tabla_photo)


def crear_photo():
    """Solicita los datos requeridos y crea una foto."""
    id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
    titulo = input('Título de la Foto: ')
    url = input('URL de la Foto: ')
    miniatura = input('URL de la Miniatura: ')

    post_photos(id_album, titulo, url, miniatura)


def actualizar_photo():
    """Solicita los datos de una foto y actualiza sus campos."""
    id_photo = _solicitar_id_photo()
    id_album = _solicitar_entero('Ingrese ID del álbum [1-100]: ')
    titulo = input('Nuevo título de la Foto: ')
    url = input('Nueva URL de la Foto: ')
    miniatura = input('Nueva URL de la Miniatura: ')

    update_photo(id_photo, id_album, titulo, url, miniatura)


def eliminar_photo():
    """Solicita el ID de una foto y la elimina."""
    id_photo = _solicitar_entero('Ingrese ID de la foto: ')
    delete_photo(id_photo)