# Operación "Omni-Layout": El Arquitecto de Interfaces Modulares

Este proyecto implementa un **Dashboard de Control Industrial** de alto rendimiento y resiliencia visual utilizando Python y la librería Tkinter. El diseño instruccional ha sido desarrollado bajo un enfoque de arquitectura limpia y desacoplamiento de componentes.

## Justificación de la Arquitectura y Modularidad

Para cumplir con los estándares de un desarrollador **Especialista SSR**, el software se estructuró bajo el paradigma de **Programación Orientada a Objetos (POO)**. Cada zona crítica de la interfaz se encapsuló en clases independientes que heredan directamente de `tk.Frame`:

* **`ui.sidebar` (SidebarFrame):** Diseñado con un ancho estricto de 220px mediante el bloqueo de propagación geométrica (`pack_propagate(False)`), garantizando un menú de navegación lateral inalterable.
* **`ui.header` (HeaderFrame):** Módulo superior que gestiona el contexto de operación y el estado síncrono del sistema.
* **`ui.main_content` (MainContentFrame):** Área central dinámica que implementa un **diseño híbrido**. Utiliza `.pack()` para la macro-estructura y `.grid()` con pesos uniformes (`weight=1, uniform="equal"`) para lograr que las tarjetas de métricas críticas se expandan de manera matemáticamente simétrica al redimensionar la ventana principal.

Toda la aplicación adopta una estética **Dark Mode Industrial** centralizada en el módulo `core.styles`, asegurando la consistencia cromática, accesibilidad tipográfica y facilidad de mantenimiento.

## Resiliencia y Reglas de Geometría

Para erradicar el riesgo de un colapso en el renderizado (*Layout Collapse*), la ventana principal (`main.py`) actúa únicamente como orquestador raíz y establece un límite de dimensiones mínimas (`minsize(850, 600)`). Esto asegura que la interfaz mantenga una visualización óptima en un rango completo de resoluciones desde 800x600 hasta 1920x1080 píxeles, desbloqueando con éxito la insignia **"Responsive Ninja"**.

---

## Entregables y Evidencias de Soporte

Los componentes documentales y demostrativos requeridos por la metodología ABP se encuentran organizados dentro del directorio de producción del proyecto:

1. **Plano de Ingeniería de Software:** * Archivo: `evidencias/blueprint.pdf`
   * Descripción: Documento técnico que detalla el mapa analógico de la interfaz, el desglose atómico de los contenedores y la matriz de estrategias de geometría híbrida.
   
2. **Video de Demostración Crítica (60 segundos):** * Archivo: `evidencias/demostracion_P8_M3.mp4`
   * Descripción: Registro audiovisual en alta definición que valida el correcto arranque del entorno gráfico, la interactividad de los componentes de navegación y la resiliencia elástica de los contenedores anidados en fase de redimensionamiento dinámico.

## Ejecución
1. Instalar dependencias
```bash
pip install -r requirements.txt
```

2. Lanzar aplicación
```bash
python main.py
```