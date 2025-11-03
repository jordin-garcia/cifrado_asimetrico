"""
Punto de entrada principal de la aplicación.
"""

import tkinter as tk
from interfaz_gui import AplicacionCifrado


def main():
    ventana_principal = tk.Tk()
    AplicacionCifrado(ventana_principal)
    ventana_principal.mainloop()


if __name__ == "__main__":
    main()
