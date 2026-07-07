# ui/main_content.py
import tkinter as tk
from core.styles import BG_PRIMARY, BG_SURFACE, ACCENT, TEXT_PRIMARY, TEXT_SECONDARY, FONT_SUBTITLE, FONT_BODY, FONT_TITLE


class MainContentFrame(tk.Frame):
    def __init__(self, parent, **kwargs):
        # Nivel de Anidamiento 1: Área de contenido principal
        super().__init__(parent, bg=BG_PRIMARY, **kwargs)
        self.init_layout()

    def init_layout(self):
        # --- NIVEL 2 DE ANIDAMIENTO: Segmentación del contenido en dos macro-zonas ---
        self.frame_stats_cards = tk.Frame(self, bg=BG_PRIMARY)
        self.frame_data_table = tk.Frame(self, bg=BG_PRIMARY)

        # El área de tarjetas ocupa su espacio horizontal fijo, la tabla absorbe el resto (.pack responsivo)
        self.frame_stats_cards.pack(fill="x", padx=20, pady=15)
        self.frame_data_table.pack(fill="both", expand=True, padx=20, pady=5)

        self.build_stats_cards()
        self.build_data_table()

    def build_stats_cards(self):
        # Distribución en columnas uniformes que se expanden proporcionalmente al maximizar
        self.frame_stats_cards.columnconfigure((0, 1, 2), weight=1, uniform="equal")

        metrics = [
            ("Eficiencia General", "94.2%", "#03DAC6"),
            ("Temperatura Núcleo", "42 °C", "#FF5555"),
            ("Carga del Sistema", "28.4%", "#BB86FC")
        ]

        # --- NIVEL 3 DE ANIDAMIENTO: Generación de las tarjetas individuales (Matryoshka Master) ---
        for i, (title, value, color) in enumerate(metrics):
            card = tk.Frame(self.frame_stats_cards, bg=BG_SURFACE, bd=1, relief="groove")
            card.grid(row=0, column=i, padx=8, sticky="nsew")

            lbl_title = tk.Label(card, text=title, bg=BG_SURFACE, fg=TEXT_SECONDARY, font=FONT_BODY)
            lbl_title.pack(anchor="w", padx=15, pady=(12, 2))

            lbl_value = tk.Label(card, text=value, bg=BG_SURFACE, fg=color, font=FONT_TITLE)
            lbl_value.pack(anchor="w", padx=15, pady=(0, 12))

    def build_data_table(self):
        lbl_sec = tk.Label(
            self.frame_data_table, text="Monitoreo de Procesos Críticos",
            bg=BG_PRIMARY, fg=TEXT_PRIMARY, font=FONT_SUBTITLE
        )
        lbl_sec.pack(anchor="w", pady=(0, 10))

        # Contenedor hundido (sunken) simulando el área de datos/logs industriales
        table_mock = tk.Frame(self.frame_data_table, bg=BG_SURFACE, bd=1, relief="sunken")
        table_mock.pack(fill="both", expand=True)

        lbl_info = tk.Label(
            table_mock, text="[ Terminal de Datos / Logs de Operación Industrial Activos ]",
            bg=BG_SURFACE, fg=TEXT_SECONDARY, font=FONT_BODY
        )
        lbl_info.place(relx=0.5, rely=0.5, anchor="center")