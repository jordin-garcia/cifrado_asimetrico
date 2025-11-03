"""
Interfaz gráfica de usuario para la aplicación de cifrado asimétrico.
Implementa pestañas para gestión de claves, cifrado/descifrado y firma/verificación.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog, scrolledtext
import gestor_claves
import cifrador
import firmador


class AplicacionCifrado:
    def __init__(self, ventana_principal):
        self.ventana = ventana_principal
        self.ventana.title("Aplicación de Cifrado Asimétrico y Firma Digital")
        self.ventana.geometry("800x600")

        # Variables para almacenar las claves en memoria
        self.clave_privada = None
        self.clave_publica = None

        # Crear notebook (pestañas)
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(expand=True, fill="both", padx=10, pady=10)

        # Crear las tres pestañas
        self.crear_pestaña_claves()
        self.crear_pestaña_cifrado()
        self.crear_pestaña_firma()

    def crear_pestaña_claves(self):
        pestaña_claves = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_claves, text="Gestión de Claves")

        # Frame para generar claves
        frame_generar = ttk.LabelFrame(
            pestaña_claves, text="Generar Nuevo Par de Claves", padding=10
        )
        frame_generar.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            frame_generar, text="Generar Claves RSA", command=self.generar_claves
        ).pack(pady=5)

        # Frame para guardar claves
        frame_guardar = ttk.LabelFrame(
            pestaña_claves, text="Guardar Claves", padding=10
        )
        frame_guardar.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            frame_guardar,
            text="Guardar Clave Privada",
            command=self.guardar_clave_privada,
        ).pack(pady=5)

        ttk.Button(
            frame_guardar,
            text="Guardar Clave Pública",
            command=self.guardar_clave_publica,
        ).pack(pady=5)

        # Frame para cargar claves
        frame_cargar = ttk.LabelFrame(
            pestaña_claves, text="Cargar Claves Existentes", padding=10
        )
        frame_cargar.pack(fill="x", padx=10, pady=10)

        ttk.Button(
            frame_cargar, text="Cargar Clave Privada", command=self.cargar_clave_privada
        ).pack(pady=5)

        ttk.Button(
            frame_cargar, text="Cargar Clave Pública", command=self.cargar_clave_publica
        ).pack(pady=5)

        # Área de texto para estado de las claves
        frame_estado = ttk.LabelFrame(
            pestaña_claves, text="Estado de las Claves", padding=10
        )
        frame_estado.pack(fill="both", expand=True, padx=10, pady=10)

        self.texto_estado_claves = scrolledtext.ScrolledText(frame_estado, height=10)
        self.texto_estado_claves.pack(fill="both", expand=True)
        self.actualizar_estado_claves()

    def crear_pestaña_cifrado(self):
        pestaña_cifrado = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_cifrado, text="Cifrar/Descifrar")

        # Frame para mensaje original
        frame_original = ttk.LabelFrame(
            pestaña_cifrado, text="Mensaje Original", padding=10
        )
        frame_original.pack(fill="both", expand=True, padx=10, pady=5)

        self.texto_original = scrolledtext.ScrolledText(frame_original, height=6)
        self.texto_original.pack(fill="both", expand=True)

        frame_botones_original = ttk.Frame(frame_original)
        frame_botones_original.pack(fill="x", pady=5)

        ttk.Button(
            frame_botones_original,
            text="Cargar desde Archivo",
            command=self.cargar_archivo_texto,
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_botones_original, text="Cifrar", command=self.cifrar_mensaje
        ).pack(side="left", padx=5)

        # Frame para mensaje cifrado
        frame_cifrado = ttk.LabelFrame(
            pestaña_cifrado, text="Mensaje Cifrado (Base64)", padding=10
        )
        frame_cifrado.pack(fill="both", expand=True, padx=10, pady=5)

        self.texto_cifrado = scrolledtext.ScrolledText(frame_cifrado, height=6)
        self.texto_cifrado.pack(fill="both", expand=True)

        frame_botones_cifrado = ttk.Frame(frame_cifrado)
        frame_botones_cifrado.pack(fill="x", pady=5)

        ttk.Button(
            frame_botones_cifrado,
            text="Guardar Cifrado",
            command=self.guardar_mensaje_cifrado,
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_botones_cifrado,
            text="Cargar Cifrado",
            command=self.cargar_mensaje_cifrado,
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_botones_cifrado, text="Descifrar", command=self.descifrar_mensaje
        ).pack(side="left", padx=5)

        # Frame para mensaje descifrado
        frame_descifrado = ttk.LabelFrame(
            pestaña_cifrado, text="Mensaje Descifrado", padding=10
        )
        frame_descifrado.pack(fill="both", expand=True, padx=10, pady=5)

        self.texto_descifrado = scrolledtext.ScrolledText(frame_descifrado, height=6)
        self.texto_descifrado.pack(fill="both", expand=True)

    def crear_pestaña_firma(self):
        pestaña_firma = ttk.Frame(self.notebook)
        self.notebook.add(pestaña_firma, text="Firmar/Verificar")

        # Frame para mensaje a firmar
        frame_mensaje = ttk.LabelFrame(
            pestaña_firma, text="Mensaje a Firmar/Verificar", padding=10
        )
        frame_mensaje.pack(fill="both", expand=True, padx=10, pady=5)

        self.texto_firmar = scrolledtext.ScrolledText(frame_mensaje, height=8)
        self.texto_firmar.pack(fill="both", expand=True)

        frame_botones_mensaje = ttk.Frame(frame_mensaje)
        frame_botones_mensaje.pack(fill="x", pady=5)

        ttk.Button(
            frame_botones_mensaje,
            text="Cargar desde Archivo",
            command=self.cargar_archivo_firmar,
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_botones_mensaje, text="Firmar Mensaje", command=self.firmar_mensaje
        ).pack(side="left", padx=5)

        # Frame para firma
        frame_firma = ttk.LabelFrame(
            pestaña_firma, text="Firma Digital (Base64)", padding=10
        )
        frame_firma.pack(fill="both", expand=True, padx=10, pady=5)

        self.texto_firma = scrolledtext.ScrolledText(frame_firma, height=6)
        self.texto_firma.pack(fill="both", expand=True)

        frame_botones_firma = ttk.Frame(frame_firma)
        frame_botones_firma.pack(fill="x", pady=5)

        ttk.Button(
            frame_botones_firma, text="Guardar Firma", command=self.guardar_firma
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_botones_firma, text="Cargar Firma", command=self.cargar_firma
        ).pack(side="left", padx=5)

        ttk.Button(
            frame_botones_firma, text="Verificar Firma", command=self.verificar_firma
        ).pack(side="left", padx=5)

        # Frame para resultado de verificación
        frame_resultado = ttk.LabelFrame(
            pestaña_firma, text="Resultado de Verificación", padding=10
        )
        frame_resultado.pack(fill="x", padx=10, pady=5)

        self.etiqueta_resultado = ttk.Label(
            frame_resultado, text="Sin verificar", font=("Arial", 12, "bold")
        )
        self.etiqueta_resultado.pack(pady=10)

    # Métodos para gestión de claves

    def generar_claves(self):
        try:
            self.clave_privada, self.clave_publica = gestor_claves.generar_par_claves()
            self.actualizar_estado_claves()
            messagebox.showinfo("Éxito", "Par de claves generado exitosamente.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al generar claves: {str(e)}")

    def guardar_clave_privada(self):
        if not self.clave_privada:
            messagebox.showwarning(
                "Advertencia",
                "No hay clave privada en memoria. Genere o cargue una primero.",
            )
            return

        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=".pem",
            filetypes=[("Archivo PEM", "*.pem"), ("Todos los archivos", "*.*")],
        )

        if ruta_archivo:
            try:
                gestor_claves.guardar_clave_privada(self.clave_privada, ruta_archivo)
                messagebox.showinfo("Éxito", "Clave privada guardada exitosamente.")
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Error al guardar clave privada: {str(e)}"
                )

    def guardar_clave_publica(self):
        if not self.clave_publica:
            messagebox.showwarning(
                "Advertencia",
                "No hay clave pública en memoria. Genere o cargue una primero.",
            )
            return

        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=".pem",
            filetypes=[("Archivo PEM", "*.pem"), ("Todos los archivos", "*.*")],
        )

        if ruta_archivo:
            try:
                gestor_claves.guardar_clave_publica(self.clave_publica, ruta_archivo)
                messagebox.showinfo("Éxito", "Clave pública guardada exitosamente.")
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Error al guardar clave pública: {str(e)}"
                )

    def cargar_clave_privada(self):
        ruta_archivo = filedialog.askopenfilename(filetypes=[("Archivo PEM", "*.pem")])

        if ruta_archivo:
            try:
                self.clave_privada = gestor_claves.cargar_clave_privada(ruta_archivo)
                self.actualizar_estado_claves()
                messagebox.showinfo("Éxito", "Clave privada cargada exitosamente.")
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Error al cargar clave privada: {str(e)}"
                )

    def cargar_clave_publica(self):
        ruta_archivo = filedialog.askopenfilename(filetypes=[("Archivo PEM", "*.pem")])

        if ruta_archivo:
            try:
                self.clave_publica = gestor_claves.cargar_clave_publica(ruta_archivo)
                self.actualizar_estado_claves()
                messagebox.showinfo("Éxito", "Clave pública cargada exitosamente.")
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Error al cargar clave pública: {str(e)}"
                )

    def actualizar_estado_claves(self):
        # Habilitar temporalmente para editar
        self.texto_estado_claves.config(state="normal")
        self.texto_estado_claves.delete("1.0", tk.END)

        estado_privada = "✓ Cargada" if self.clave_privada else "✗ No disponible"
        estado_publica = "✓ Cargada" if self.clave_publica else "✗ No disponible"

        texto_estado = f"Clave Privada: {estado_privada}\n"
        texto_estado += f"Clave Pública: {estado_publica}\n\n"

        if self.clave_privada:
            tamaño = self.clave_privada.key_size
            texto_estado += f"Tamaño de clave: {tamaño} bits\n"

        self.texto_estado_claves.insert("1.0", texto_estado)
        # Deshabilitar para que sea solo lectura
        self.texto_estado_claves.config(state="disabled")

    # Métodos para cifrado y descifrado

    def cargar_archivo_texto(self):
        ruta_archivo = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt")]
        )

        if ruta_archivo:
            try:
                with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                self.texto_original.delete("1.0", tk.END)
                self.texto_original.insert("1.0", contenido)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar archivo: {str(e)}")

    def cifrar_mensaje(self):
        if not self.clave_publica:
            messagebox.showwarning(
                "Advertencia", "Debe cargar una clave pública primero."
            )
            return

        mensaje = self.texto_original.get("1.0", tk.END).strip()
        if not mensaje:
            messagebox.showwarning("Advertencia", "Ingrese un mensaje para cifrar.")
            return

        try:
            mensaje_cifrado = cifrador.cifrar_mensaje(mensaje, self.clave_publica)
            mensaje_base64 = cifrador.mensaje_cifrado_a_base64(mensaje_cifrado)
            self.texto_cifrado.delete("1.0", tk.END)
            self.texto_cifrado.insert("1.0", mensaje_base64)
            messagebox.showinfo("Éxito", "Mensaje cifrado exitosamente.")
        except Exception as e:
            messagebox.showerror(
                "Error",
                f"Error al cifrar mensaje: {str(e)}\n\nNota: RSA tiene límites de tamaño. Para mensajes grandes, use archivos más pequeños.",
            )

    def descifrar_mensaje(self):
        if not self.clave_privada:
            messagebox.showwarning(
                "Advertencia", "Debe cargar una clave privada primero."
            )
            return

        mensaje_base64 = self.texto_cifrado.get("1.0", tk.END).strip()
        if not mensaje_base64:
            messagebox.showwarning(
                "Advertencia", "No hay mensaje cifrado para descifrar."
            )
            return

        try:
            mensaje_cifrado = cifrador.base64_a_mensaje_cifrado(mensaje_base64)
            mensaje_descifrado = cifrador.descifrar_mensaje(
                mensaje_cifrado, self.clave_privada
            )
            self.texto_descifrado.delete("1.0", tk.END)
            self.texto_descifrado.insert("1.0", mensaje_descifrado)
            messagebox.showinfo("Éxito", "Mensaje descifrado exitosamente.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al descifrar mensaje: {str(e)}")

    def guardar_mensaje_cifrado(self):
        mensaje_cifrado = self.texto_cifrado.get("1.0", tk.END).strip()
        if not mensaje_cifrado:
            messagebox.showwarning(
                "Advertencia", "No hay mensaje cifrado para guardar."
            )
            return

        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=".enc",
            filetypes=[("Archivo cifrado", "*.enc"), ("Todos los archivos", "*.*")],
        )

        if ruta_archivo:
            try:
                with open(ruta_archivo, "w", encoding="utf-8") as archivo:
                    archivo.write(mensaje_cifrado)
                messagebox.showinfo("Éxito", "Mensaje cifrado guardado exitosamente.")
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Error al guardar mensaje cifrado: {str(e)}"
                )

    def cargar_mensaje_cifrado(self):
        ruta_archivo = filedialog.askopenfilename(
            filetypes=[("Archivo cifrado", "*.enc")]
        )

        if ruta_archivo:
            try:
                with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                self.texto_cifrado.delete("1.0", tk.END)
                self.texto_cifrado.insert("1.0", contenido)
            except Exception as e:
                messagebox.showerror(
                    "Error", f"Error al cargar mensaje cifrado: {str(e)}"
                )

    # Métodos para firma digital

    def cargar_archivo_firmar(self):
        ruta_archivo = filedialog.askopenfilename(
            filetypes=[("Archivos de texto", "*.txt")]
        )

        if ruta_archivo:
            try:
                with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                self.texto_firmar.delete("1.0", tk.END)
                self.texto_firmar.insert("1.0", contenido)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar archivo: {str(e)}")

    def firmar_mensaje(self):
        if not self.clave_privada:
            messagebox.showwarning(
                "Advertencia", "Debe cargar una clave privada primero."
            )
            return

        mensaje = self.texto_firmar.get("1.0", tk.END).strip()
        if not mensaje:
            messagebox.showwarning("Advertencia", "Ingrese un mensaje para firmar.")
            return

        try:
            firma = firmador.firmar_mensaje(mensaje, self.clave_privada)
            firma_base64 = firmador.firma_a_base64(firma)
            self.texto_firma.delete("1.0", tk.END)
            self.texto_firma.insert("1.0", firma_base64)
            self.etiqueta_resultado.config(text="Mensaje firmado", foreground="blue")
            messagebox.showinfo("Éxito", "Mensaje firmado exitosamente.")
        except Exception as e:
            messagebox.showerror("Error", f"Error al firmar mensaje: {str(e)}")

    def verificar_firma(self):
        if not self.clave_publica:
            messagebox.showwarning(
                "Advertencia", "Debe cargar una clave pública primero."
            )
            return

        mensaje = self.texto_firmar.get("1.0", tk.END).strip()
        firma_base64 = self.texto_firma.get("1.0", tk.END).strip()

        if not mensaje or not firma_base64:
            messagebox.showwarning(
                "Advertencia", "Debe tener tanto el mensaje como la firma."
            )
            return

        try:
            firma = firmador.base64_a_firma(firma_base64)
            es_valida = firmador.verificar_firma(mensaje, firma, self.clave_publica)

            if es_valida:
                self.etiqueta_resultado.config(
                    text="✓ FIRMA VÁLIDA", foreground="green"
                )
                messagebox.showinfo("Verificación", "La firma es válida y auténtica.")
            else:
                self.etiqueta_resultado.config(
                    text="✗ FIRMA INVÁLIDA", foreground="red"
                )
                messagebox.showwarning("Verificación", "La firma NO es válida.")
        except Exception as e:
            self.etiqueta_resultado.config(text="✗ ERROR", foreground="red")
            messagebox.showerror("Error", f"Error al verificar firma: {str(e)}")

    def guardar_firma(self):
        firma = self.texto_firma.get("1.0", tk.END).strip()
        if not firma:
            messagebox.showwarning("Advertencia", "No hay firma para guardar.")
            return

        ruta_archivo = filedialog.asksaveasfilename(
            defaultextension=".sig",
            filetypes=[("Archivo de firma", "*.sig"), ("Todos los archivos", "*.*")],
        )

        if ruta_archivo:
            try:
                with open(ruta_archivo, "w", encoding="utf-8") as archivo:
                    archivo.write(firma)
                messagebox.showinfo("Éxito", "Firma guardada exitosamente.")
            except Exception as e:
                messagebox.showerror("Error", f"Error al guardar firma: {str(e)}")

    def cargar_firma(self):
        ruta_archivo = filedialog.askopenfilename(
            filetypes=[("Archivo de firma", "*.sig")]
        )

        if ruta_archivo:
            try:
                with open(ruta_archivo, "r", encoding="utf-8") as archivo:
                    contenido = archivo.read()
                self.texto_firma.delete("1.0", tk.END)
                self.texto_firma.insert("1.0", contenido)
            except Exception as e:
                messagebox.showerror("Error", f"Error al cargar firma: {str(e)}")
