"""
Módulo para la gestión de claves RSA asimétricas.
Permite generar, guardar y cargar pares de claves pública/privada.
"""

from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.backends import default_backend


def generar_par_claves(tamaño=2048):
    clave_privada = rsa.generate_private_key(
        public_exponent=65537, key_size=tamaño, backend=default_backend()
    )
    clave_publica = clave_privada.public_key()
    return clave_privada, clave_publica


def guardar_clave_privada(clave, ruta_archivo, contraseña=None):
    if contraseña:
        algoritmo_cifrado = serialization.BestAvailableEncryption(contraseña.encode())
    else:
        algoritmo_cifrado = serialization.NoEncryption()

    pem = clave.private_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PrivateFormat.PKCS8,
        encryption_algorithm=algoritmo_cifrado,
    )

    with open(ruta_archivo, "wb") as archivo:
        archivo.write(pem)


def guardar_clave_publica(clave, ruta_archivo):
    pem = clave.public_bytes(
        encoding=serialization.Encoding.PEM,
        format=serialization.PublicFormat.SubjectPublicKeyInfo,
    )

    with open(ruta_archivo, "wb") as archivo:
        archivo.write(pem)


def cargar_clave_privada(ruta_archivo, contraseña=None):
    with open(ruta_archivo, "rb") as archivo:
        clave_privada = serialization.load_pem_private_key(
            archivo.read(),
            password=contraseña.encode() if contraseña else None,
            backend=default_backend(),
        )
    return clave_privada


def cargar_clave_publica(ruta_archivo):
    with open(ruta_archivo, "rb") as archivo:
        clave_publica = serialization.load_pem_public_key(
            archivo.read(), backend=default_backend()
        )
    return clave_publica
