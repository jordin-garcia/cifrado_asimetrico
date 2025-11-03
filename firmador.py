"""
Módulo para firma digital y verificación de mensajes y archivos.
Utiliza padding PSS con SHA-256 para mayor seguridad.
"""

from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature
import base64


def firmar_mensaje(mensaje, clave_privada):
    mensaje_bytes = mensaje.encode("utf-8")

    firma = clave_privada.sign(
        mensaje_bytes,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256(),
    )

    return firma


def verificar_firma(mensaje, firma, clave_publica):
    try:
        mensaje_bytes = mensaje.encode("utf-8")
        clave_publica.verify(
            firma,
            mensaje_bytes,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256(),
        )
        return True
    except InvalidSignature:
        return False


def firmar_archivo(ruta_archivo, ruta_firma, clave_privada):
    with open(ruta_archivo, "rb") as archivo:
        contenido = archivo.read()

    firma = clave_privada.sign(
        contenido,
        padding.PSS(
            mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH
        ),
        hashes.SHA256(),
    )

    with open(ruta_firma, "wb") as archivo:
        archivo.write(firma)


def verificar_firma_archivo(ruta_archivo, ruta_firma, clave_publica):
    try:
        with open(ruta_archivo, "rb") as archivo:
            contenido = archivo.read()

        with open(ruta_firma, "rb") as archivo:
            firma = archivo.read()

        clave_publica.verify(
            firma,
            contenido,
            padding.PSS(
                mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH
            ),
            hashes.SHA256(),
        )
        return True
    except InvalidSignature:
        return False


def firma_a_base64(firma):
    return base64.b64encode(firma).decode("utf-8")


def base64_a_firma(firma_base64):
    return base64.b64decode(firma_base64.encode("utf-8"))
