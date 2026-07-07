# ui/header.py
import tkinter as tk
from core.styles import BG_SURFACE, TEXT_PRIMARY, TEXT_SECONDARY, FONT_TITLE, FONT_BODY


class HeaderFrame(tk.Frame):
    def __init__(self, parent, **kwargs):
        # Nivel de Anidamiento 1: Header en la parte superior del contenedor derecho
        super().__init__(parent, bg=BG_SURFACE, height=65, bd=1, relief="flat", **kwargs)
        self.pack_propagate(False)
        self.init_ui()

    def init_ui(self):
        # Título dinámico
        lbl_panel = tk.Label(
            self, text="Panel de Control Industrial", bg=BG_SURFACE,
            fg=TEXT_PRIMARY, font=FONT_TITLE
        )
        lbl_panel.pack(side="left", padx=20)

        # Información del Operador logueado
        lbl_user = tk.Label(
            self, text="Operador: Nayib | Sistema: ONLINE", bg=BG_SURFACE,
            fg=TEXT_SECONDARY, font=FONT_BODY
        )
        lbl_user.pack(side="right", padx=20)