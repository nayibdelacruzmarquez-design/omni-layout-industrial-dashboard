# main.py
import tkinter as tk
from core.styles import BG_PRIMARY
from ui.sidebar import SidebarFrame
from ui.header import HeaderFrame
from ui.main_content import MainContentFrame


class OmniLayoutApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Operación Omni-Layout | Arquitecto de Interfaces Modulares")
        self.root.geometry("1040x660")

        # Garantiza consistencia visual y evita rupturas de diseño
        self.root.minsize(850, 600)

        self.init_base_layout()

    def init_base_layout(self):
        # 1. Instanciar Sidebar (Ancho fijo a la izquierda)
        self.sidebar = SidebarFrame(self.root)
        self.sidebar.pack(side="left", fill="y")

        # 2. Contenedor Maestro Derecho (Absorbe la pantalla restante)
        self.right_container = tk.Frame(self.root, bg=BG_PRIMARY)
        self.right_container.pack(side="right", fill="both", expand=True)
 
        # 3. Instanciar Header (Superior del contenedor derecho)
        self.header = HeaderFrame(self.right_container)
        self.header.pack(side="top", fill="x")

        # 4. Instanciar Main Content (Inferior del contenedor derecho, 100% expandible)
        self.main_content = MainContentFrame(self.right_container)
        self.main_content.pack(side="bottom", fill="both", expand=True)


if __name__ == "__main__":
    root = tk.Tk()
    app = OmniLayoutApp(root)
    root.mainloop()