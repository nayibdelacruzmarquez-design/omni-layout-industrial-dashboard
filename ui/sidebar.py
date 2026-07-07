# ui/sidebar.py
import tkinter as tk
from core.styles import BG_SIDEBAR, ACCENT, TEXT_PRIMARY, FONT_SUBTITLE, FONT_BODY


class SidebarFrame(tk.Frame):
    def __init__(self, parent, **kwargs):
        # Nivel de Anidamiento 1: Sidebar acoplado a la raíz
        super().__init__(parent, bg=BG_SIDEBAR, width=220, **kwargs)
        self.pack_propagate(False)
        self.init_ui()

    def init_ui(self):
        # Título de la aplicación
        lbl_title = tk.Label(
            self, text="⚙️ OMNI-LAYOUT", bg=BG_SIDEBAR,
            fg=ACCENT, font=FONT_SUBTITLE
        )
        lbl_title.pack(pady=25, padx=15, anchor="w")

        # Opciones del menú interactivo
        opciones = ["Dashboard", "Analíticas", "Dispositivos", "Configuración"]
        for opcion in opciones:
            btn = tk.Button(
                self, text=f"  {opcion}", bg=BG_SIDEBAR, fg=TEXT_PRIMARY,
                font=FONT_BODY, bd=0, activebackground=ACCENT,
                activeforeground=BG_SIDEBAR, anchor="w", cursor="hand2"
            )
            btn.pack(fill="x", ipady=12, padx=10, pady=2)