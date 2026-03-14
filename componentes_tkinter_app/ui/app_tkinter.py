import tkinter as tk
from tkinter import ttk, messagebox


class AppTkinterDemo:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Demo de Componentes UI - Tkinter")
        self.root.geometry("1100x720")
        self.root.minsize(980, 650)

        # Variables de control
        self.var_nombre = tk.StringVar()
        self.var_correo = tk.StringVar()
        self.var_ciudad = tk.StringVar(value="Quito")
        self.var_genero = tk.StringVar(value="Masculino")
        self.var_terminos = tk.BooleanVar(value=False)
        self.var_nivel = tk.IntVar(value=5)
        self.var_edad = tk.StringVar(value="18")
        self.var_progreso = tk.IntVar(value=40)

        self._crear_menu()
        self._crear_estilo()
        self._crear_interfaz()

    def _crear_menu(self):
        barra_menu = tk.Menu(self.root)

        menu_archivo = tk.Menu(barra_menu, tearoff=0)
        menu_archivo.add_command(label="Nuevo", command=self._accion_demo)
        menu_archivo.add_command(label="Limpiar formulario", command=self._limpiar_campos)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.root.destroy)

        menu_ayuda = tk.Menu(barra_menu, tearoff=0)
        menu_ayuda.add_command(label="Acerca de", command=self._mostrar_acerca_de)

        barra_menu.add_cascade(label="Archivo", menu=menu_archivo)
        barra_menu.add_cascade(label="Ayuda", menu=menu_ayuda)

        self.root.config(menu=barra_menu)

    def _crear_estilo(self):
        style = ttk.Style()
        theme_actual = style.theme_use()
        print(f"Tema ttk activo: {theme_actual}")

    def _crear_interfaz(self):
        contenedor = ttk.Frame(self.root, padding=12)
        contenedor.pack(fill="both", expand=True)

        titulo = ttk.Label(
            contenedor,
            text="Galería de Componentes UI en Tkinter",
            font=("Segoe UI", 18, "bold")
        )
        titulo.pack(anchor="w", pady=(0, 10))

        subtitulo = ttk.Label(
            contenedor,
            text="Material ilustrativo para reconocer los widgets más utilizados en interfaces gráficas con Tkinter y ttk."
        )
        subtitulo.pack(anchor="w", pady=(0, 12))

        notebook = ttk.Notebook(contenedor)
        notebook.pack(fill="both", expand=True)

        tab_formularios = ttk.Frame(notebook, padding=12)
        tab_seleccion = ttk.Frame(notebook, padding=12)
        tab_visualizacion = ttk.Frame(notebook, padding=12)
        tab_contenedores = ttk.Frame(notebook, padding=12)

        notebook.add(tab_formularios, text="Entradas")
        notebook.add(tab_seleccion, text="Selección")
        notebook.add(tab_visualizacion, text="Visualización")
        notebook.add(tab_contenedores, text="Contenedores")

        self._tab_formularios(tab_formularios)
        self._tab_seleccion(tab_seleccion)
        self._tab_visualizacion(tab_visualizacion)
        self._tab_contenedores(tab_contenedores)

        barra_estado = ttk.Label(
            self.root,
            text="Estado: aplicación cargada correctamente",
            relief="sunken",
            anchor="w",
            padding=8
        )
        barra_estado.pack(side="bottom", fill="x")

    def _tab_formularios(self, parent):
        marco = ttk.LabelFrame(parent, text="Widgets de entrada de datos", padding=12)
        marco.pack(fill="both", expand=True)

        ttk.Label(marco, text="Label: Nombre").grid(row=0, column=0, sticky="w", padx=8, pady=8)
        ttk.Entry(marco, textvariable=self.var_nombre, width=35).grid(row=0, column=1, sticky="w", padx=8, pady=8)

        ttk.Label(marco, text="Label: Correo").grid(row=1, column=0, sticky="w", padx=8, pady=8)
        ttk.Entry(marco, textvariable=self.var_correo, width=35).grid(row=1, column=1, sticky="w", padx=8, pady=8)

        ttk.Label(marco, text="Combobox: Ciudad").grid(row=2, column=0, sticky="w", padx=8, pady=8)
        combo_ciudad = ttk.Combobox(
            marco,
            textvariable=self.var_ciudad,
            values=["Quito", "Guayaquil", "Cuenca", "Ambato", "Puyo"],
            state="readonly",
            width=32
        )
        combo_ciudad.grid(row=2, column=1, sticky="w", padx=8, pady=8)

        ttk.Label(marco, text="Spinbox: Edad").grid(row=3, column=0, sticky="w", padx=8, pady=8)
        spin_edad = ttk.Spinbox(marco, from_=15, to=70, textvariable=self.var_edad, width=10)
        spin_edad.grid(row=3, column=1, sticky="w", padx=8, pady=8)

        ttk.Label(marco, text="Text: Comentario").grid(row=4, column=0, sticky="nw", padx=8, pady=8)
        self.text_comentario = tk.Text(marco, width=40, height=6)
        self.text_comentario.grid(row=4, column=1, sticky="w", padx=8, pady=8)
        self.text_comentario.insert("1.0", "Aquí puedes escribir texto libre...")

        frame_botones = ttk.Frame(marco)
        frame_botones.grid(row=5, column=0, columnspan=2, sticky="w", padx=8, pady=12)

        ttk.Button(frame_botones, text="Mostrar datos", command=self._mostrar_datos).pack(side="left", padx=5)
        ttk.Button(frame_botones, text="Limpiar", command=self._limpiar_campos).pack(side="left", padx=5)
        ttk.Button(frame_botones, text="MessageBox", command=self._mostrar_messagebox).pack(side="left", padx=5)

        for i in range(2):
            marco.columnconfigure(i, weight=1)

    def _tab_seleccion(self, parent):
        marco = ttk.LabelFrame(parent, text="Widgets de selección", padding=12)
        marco.pack(fill="both", expand=True)

        # Radiobuttons
        frame_radio = ttk.LabelFrame(marco, text="Radiobutton", padding=10)
        frame_radio.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")

        ttk.Radiobutton(frame_radio, text="Masculino", variable=self.var_genero, value="Masculino").pack(anchor="w", pady=4)
        ttk.Radiobutton(frame_radio, text="Femenino", variable=self.var_genero, value="Femenino").pack(anchor="w", pady=4)
        ttk.Radiobutton(frame_radio, text="Otro", variable=self.var_genero, value="Otro").pack(anchor="w", pady=4)

        # Checkbutton
        frame_check = ttk.LabelFrame(marco, text="Checkbutton", padding=10)
        frame_check.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        ttk.Checkbutton(
            frame_check,
            text="Acepto los términos y condiciones",
            variable=self.var_terminos
        ).pack(anchor="w", pady=6)

        # Scale
        frame_scale = ttk.LabelFrame(marco, text="Scale", padding=10)
        frame_scale.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        ttk.Label(frame_scale, text="Nivel de satisfacción").pack(anchor="w")
        scale = ttk.Scale(
            frame_scale,
            from_=0,
            to=10,
            variable=self.var_nivel,
            orient="horizontal",
            length=250
        )
        scale.pack(anchor="w", pady=8)
        ttk.Label(frame_scale, textvariable=self.var_nivel).pack(anchor="w")

        # Progressbar
        frame_progress = ttk.LabelFrame(marco, text="Progressbar", padding=10)
        frame_progress.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")

        self.progress = ttk.Progressbar(
            frame_progress,
            orient="horizontal",
            mode="determinate",
            maximum=100,
            variable=self.var_progreso,
            length=250
        )
        self.progress.pack(anchor="w", pady=8)

        ttk.Button(frame_progress, text="Avanzar +10", command=self._avanzar_progreso).pack(anchor="w", pady=4)
        ttk.Button(frame_progress, text="Reiniciar", command=self._reiniciar_progreso).pack(anchor="w", pady=4)

        marco.columnconfigure(0, weight=1)
        marco.columnconfigure(1, weight=1)

    def _tab_visualizacion(self, parent):
        marco = ttk.LabelFrame(parent, text="Widgets de visualización de información", padding=12)
        marco.pack(fill="both", expand=True)

        # Treeview
        frame_tree = ttk.LabelFrame(marco, text="Treeview (tabla)", padding=10)
        frame_tree.pack(fill="both", expand=True, pady=(0, 12))

        columnas = ("id", "componente", "descripcion")
        self.tree = ttk.Treeview(frame_tree, columns=columnas, show="headings", height=8)
        self.tree.heading("id", text="ID")
        self.tree.heading("componente", text="Componente")
        self.tree.heading("descripcion", text="Descripción")

        self.tree.column("id", width=60, anchor="center")
        self.tree.column("componente", width=180, anchor="w")
        self.tree.column("descripcion", width=500, anchor="w")

        datos = [
            (1, "Label", "Muestra texto informativo en la interfaz"),
            (2, "Entry", "Permite ingresar una sola línea de texto"),
            (3, "Button", "Ejecuta una acción al hacer clic"),
            (4, "Checkbutton", "Activa o desactiva una opción"),
            (5, "Radiobutton", "Permite elegir una única opción"),
            (6, "Treeview", "Muestra datos en forma de tabla"),
            (7, "Text", "Permite escribir varias líneas"),
            (8, "Notebook", "Organiza contenido en pestañas"),
        ]

        for fila in datos:
            self.tree.insert("", "end", values=fila)

        scroll_y = ttk.Scrollbar(frame_tree, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scroll_y.set)

        self.tree.pack(side="left", fill="both", expand=True)
        scroll_y.pack(side="right", fill="y")

        # Listbox
        frame_listbox = ttk.LabelFrame(marco, text="Listbox", padding=10)
        frame_listbox.pack(fill="x", expand=False)

        self.listbox = tk.Listbox(frame_listbox, height=6)
        self.listbox.pack(side="left", fill="x", expand=True)

        elementos = [
            "Label", "Entry", "Button", "Checkbutton", "Radiobutton",
            "Combobox", "Spinbox", "Scale", "Progressbar", "Treeview"
        ]
        for item in elementos:
            self.listbox.insert(tk.END, item)

        scroll_list = ttk.Scrollbar(frame_listbox, orient="vertical", command=self.listbox.yview)
        self.listbox.config(yscrollcommand=scroll_list.set)
        scroll_list.pack(side="right", fill="y")

    def _tab_contenedores(self, parent):
        principal = ttk.Frame(parent)
        principal.pack(fill="both", expand=True)

        panel_izq = ttk.LabelFrame(principal, text="Frame / LabelFrame", padding=12)
        panel_izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        ttk.Label(panel_izq, text="Este bloque demuestra el uso de contenedores.").pack(anchor="w", pady=6)
        ttk.Label(panel_izq, text="Los Frame organizan visualmente los widgets.").pack(anchor="w", pady=6)
        ttk.Separator(panel_izq, orient="horizontal").pack(fill="x", pady=10)
        ttk.Button(panel_izq, text="Acción demo", command=self._accion_demo).pack(anchor="w")

        panel_der = ttk.LabelFrame(principal, text="Resumen pedagógico", padding=12)
        panel_der.pack(side="left", fill="both", expand=True, padx=(8, 0))

        resumen = (
            "Sugerencia para clase:\n\n"
            "1. Mostrar widgets de entrada\n"
            "2. Mostrar widgets de selección\n"
            "3. Mostrar widgets de visualización\n"
            "4. Explicar que main.py solo ejecuta\n"
            "5. Explicar que ui contiene toda la parte gráfica"
        )

        etiqueta_resumen = ttk.Label(panel_der, text=resumen, justify="left")
        etiqueta_resumen.pack(anchor="w")

    def _mostrar_datos(self):
        comentario = self.text_comentario.get("1.0", "end").strip()

        datos = (
            f"Nombre: {self.var_nombre.get()}\n"
            f"Correo: {self.var_correo.get()}\n"
            f"Ciudad: {self.var_ciudad.get()}\n"
            f"Edad: {self.var_edad.get()}\n"
            f"Género: {self.var_genero.get()}\n"
            f"Acepta términos: {'Sí' if self.var_terminos.get() else 'No'}\n"
            f"Nivel: {self.var_nivel.get()}\n"
            f"Comentario: {comentario}"
        )

        messagebox.showinfo("Datos capturados", datos)

    def _limpiar_campos(self):
        self.var_nombre.set("")
        self.var_correo.set("")
        self.var_ciudad.set("Quito")
        self.var_genero.set("Masculino")
        self.var_terminos.set(False)
        self.var_nivel.set(5)
        self.var_edad.set("18")
        self.var_progreso.set(40)
        self.text_comentario.delete("1.0", "end")
        self.text_comentario.insert("1.0", "Aquí puedes escribir texto libre...")

    def _mostrar_messagebox(self):
        messagebox.showwarning(
            "Ejemplo de MessageBox",
            "Este es un ejemplo de ventana emergente en Tkinter."
        )

    def _mostrar_acerca_de(self):
        messagebox.showinfo(
            "Acerca de",
            "Aplicación demostrativa de componentes UI en Tkinter.\n"
            "Uso educativo para reconocer widgets básicos y avanzados."
        )

    def _accion_demo(self):
        messagebox.showinfo("Acción", "Has ejecutado una acción de demostración.")

    def _avanzar_progreso(self):
        valor_actual = self.var_progreso.get()
        nuevo_valor = min(valor_actual + 10, 100)
        self.var_progreso.set(nuevo_valor)

    def _reiniciar_progreso(self):
        self.var_progreso.set(0)

    def run(self):
        self.root.mainloop()