# Aplicación de Cifrado Asimétrico y Firma Digital

Aplicación de escritorio desarrollada en Python con interfaz gráfica (Tkinter) que implementa cifrado asimétrico RSA y firmas digitales para proteger la confidencialidad, autenticidad e integridad de mensajes y documentos.

## Características

- **Gestión de Claves RSA**: Generación, guardado y carga de pares de claves pública/privada
- **Cifrado/Descifrado**: Cifrado de mensajes usando clave pública y descifrado con clave privada
- **Firma Digital**: Firma de mensajes con clave privada y verificación con clave pública
- **Interfaz Gráfica Intuitiva**: Aplicación de ventanas con pestañas separadas para cada funcionalidad
- **Formato Estándar**: Claves en formato PEM, mensajes cifrados y firmas en base64

## Requisitos

- Python 3.7 o superior
- Librería `cryptography` (versión 41.0.0 o superior)

## Instalación

1. Asegúrese de tener Python instalado en su sistema
2. Instale las dependencias necesarias:

```bash
pip install cryptography
```

O usando el archivo de requisitos:

```bash
pip install -r requirements.txt
```

## Uso

### Iniciar la Aplicación

Ejecute el archivo principal:

```bash
python main.py
```

### Flujo de Trabajo Recomendado

#### 1. Gestión de Claves

**Pestaña "Gestión de Claves":**

1. Haga clic en **"Generar Claves RSA"** para crear un nuevo par de claves (2048 bits)
2. Guarde las claves usando los botones:
   - **"Guardar Clave Privada"**: Guarda la clave privada en formato .pem
   - **"Guardar Clave Pública"**: Guarda la clave pública en formato .pem
3. Para usar claves existentes, utilice:
   - **"Cargar Clave Privada"**: Carga una clave privada desde archivo
   - **"Cargar Clave Pública"**: Carga una clave pública desde archivo

**Nota:** El área de texto muestra el estado actual de las claves cargadas en memoria.

#### 2. Cifrar y Descifrar Mensajes

**Pestaña "Cifrar/Descifrar":**

**Para Cifrar:**
1. Asegúrese de tener una **clave pública** cargada
2. Escriba su mensaje en el área "Mensaje Original" o cargue un archivo de texto
3. Haga clic en **"Cifrar"**
4. El mensaje cifrado aparecerá en formato base64 en el área "Mensaje Cifrado"
5. Opcionalmente, guarde el mensaje cifrado con **"Guardar Cifrado"**

**Para Descifrar:**
1. Asegúrese de tener la **clave privada** correspondiente cargada
2. El mensaje cifrado debe estar en el área "Mensaje Cifrado" (puede cargarlo con **"Cargar Cifrado"**)
3. Haga clic en **"Descifrar"**
4. El mensaje descifrado aparecerá en el área "Mensaje Descifrado"

**Limitación:** RSA tiene un límite en el tamaño de datos que puede cifrar directamente (aproximadamente 190 bytes para claves de 2048 bits). Para mensajes más largos, considere dividirlos en partes más pequeñas.

#### 3. Firmar y Verificar Documentos

**Pestaña "Firmar/Verificar":**

**Para Firmar:**
1. Asegúrese de tener una **clave privada** cargada
2. Escriba su mensaje en el área "Mensaje a Firmar/Verificar" o cargue un archivo
3. Haga clic en **"Firmar Mensaje"**
4. La firma digital aparecerá en formato base64 en el área "Firma Digital"
5. Opcionalmente, guarde la firma con **"Guardar Firma"**

**Para Verificar:**
1. Asegúrese de tener la **clave pública** correspondiente cargada
2. El mensaje original debe estar en el área "Mensaje a Firmar/Verificar"
3. La firma debe estar en el área "Firma Digital" (puede cargarla con **"Cargar Firma"**)
4. Haga clic en **"Verificar Firma"**
5. El resultado aparecerá en el área "Resultado de Verificación":
   - **"✓ FIRMA VÁLIDA"** (verde): La firma es auténtica
   - **"✗ FIRMA INVÁLIDA"** (rojo): La firma no es válida o el mensaje fue modificado

## Estructura del Proyecto

```
cifrado_asimetrico/
├── main.py                # Punto de entrada de la aplicación
├── gestor_claves.py       # Módulo de gestión de claves RSA
├── cifrador.py            # Módulo de cifrado/descifrado
├── firmador.py            # Módulo de firma digital
├── interfaz_gui.py        # Interfaz gráfica de usuario
├── requirements.txt       # Dependencias del proyecto
└── README.md              # Este archivo
```

## Tecnologías Utilizadas

- **Python 3**: Lenguaje de programación principal
- **Tkinter**: Biblioteca para la interfaz gráfica
- **cryptography**: Biblioteca criptográfica que implementa:
  - RSA con claves de 2048 bits
  - Padding OAEP con SHA-256 para cifrado
  - Padding PSS con SHA-256 para firmas digitales
  - Serialización de claves en formato PEM

## Consideraciones de Seguridad

- Las claves RSA se generan con 2048 bits, proporcionando un buen balance entre seguridad y rendimiento
- Se utiliza padding OAEP (Optimal Asymmetric Encryption Padding) para cifrado, más seguro que PKCS#1 v1.5
- Las firmas digitales utilizan padding PSS (Probabilistic Signature Scheme) con SHA-256
- Las claves privadas deben mantenerse seguras y nunca compartirse
- Solo la clave pública debe compartirse con otros usuarios

## Casos de Uso

### Cifrado de Mensajes Confidenciales

1. **Usuario A** genera un par de claves y comparte su clave pública con **Usuario B**
2. **Usuario B** carga la clave pública de A y cifra un mensaje confidencial
3. **Usuario B** envía el mensaje cifrado a **Usuario A**
4. **Usuario A** descifra el mensaje usando su clave privada

### Firma de Documentos

1. **Usuario A** escribe un documento importante
2. **Usuario A** firma el documento con su clave privada
3. **Usuario A** envía el documento y la firma a **Usuario B**
4. **Usuario B** carga la clave pública de A y verifica la autenticidad del documento

## Solución de Problemas

### Error: "Debe cargar una clave pública/privada primero"
- Asegúrese de generar o cargar las claves necesarias en la pestaña "Gestión de Claves"

### Error al cifrar: "character maps to <undefined>"
- El mensaje puede ser demasiado largo para RSA directo. Reduzca el tamaño del mensaje.

### Error: "La firma NO es válida"
- Verifique que el mensaje no haya sido modificado
- Asegúrese de usar la clave pública correspondiente a la clave privada que firmó el mensaje
- Confirme que la firma no haya sido alterada

## Autor

Jordin García