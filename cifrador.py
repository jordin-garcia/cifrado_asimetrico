"""
Módulo para cifrado y descifrado de mensajes y archivos usando RSA.
Utiliza padding OAEP con SHA-256 para mayor seguridad.
"""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
import base64


def cifrar_mensaje(mensaje, clave_publica):
    mensaje_bytes = mensaje.encode("utf-8")

    mensaje_cifrado = clave_publica.encrypt(
        mensaje_bytes,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    return mensaje_cifrado


def descifrar_mensaje(mensaje_cifrado, clave_privada):
    mensaje_descifrado = clave_privada.decrypt(
        mensaje_cifrado,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    return mensaje_descifrado.decode("utf-8")


def cifrar_archivo(ruta_entrada, ruta_salida, clave_publica):
    with open(ruta_entrada, "rb") as archivo:
        contenido = archivo.read()

    contenido_cifrado = clave_publica.encrypt(
        contenido,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    with open(ruta_salida, "wb") as archivo:
        archivo.write(contenido_cifrado)


def descifrar_archivo(ruta_entrada, ruta_salida, clave_privada):
    with open(ruta_entrada, "rb") as archivo:
        contenido_cifrado = archivo.read()

    contenido_descifrado = clave_privada.decrypt(
        contenido_cifrado,
        padding.OAEP(
            mgf=padding.MGF1(algorithm=hashes.SHA256()),
            algorithm=hashes.SHA256(),
            label=None,
        ),
    )

    with open(ruta_salida, "wb") as archivo:
        archivo.write(contenido_descifrado)


def mensaje_cifrado_a_base64(mensaje_cifrado):
    return base64.b64encode(mensaje_cifrado).decode("utf-8")


def base64_a_mensaje_cifrado(mensaje_base64):
    return base64.b64decode(mensaje_base64.encode("utf-8"))
