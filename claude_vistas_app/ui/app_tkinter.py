import tkinter as tk
from tkinter import ttk, messagebox
from servicios.visita_servicio import VisitaServicio


class AppTkinter:
    """Interfaz gráfica de la aplicación de registro de visitantes."""

    COLOR_FONDO      = "#F0F4F8"
    COLOR_PRIMARIO   = "#2C3E50"
    COLOR_ACENTO     = "#2980B9"
    COLOR_BOTON_REG  = "#27AE60"
    COLOR_BOTON_LIM  = "#E74C3C"
    COLOR_TEXTO      = "#0828DB"
    COLOR_FILA_PAR   = "#FFFFFF"
    COLOR_FILA_IMPAR = "#EBF5FB"

    def __init__(self, root: tk.Tk, servicio: VisitaServicio):
        self.root = root
        self.servicio = servicio
        self._configurar_ventana()
        self._construir_ui()

    # ─────────────────────────── configuración ───────────────────────────

    def _configurar_ventana(self):
        self.root.title("Registro de Visitantes")
        self.root.geometry("800x560")
        self.root.resizable(False, False)
        self.root.configure(bg=self.COLOR_FONDO)

    # ────────────────────────── construcción UI ──────────────────────────

    def _construir_ui(self):
        self._crear_encabezado()
        self._crear_formulario()
        self._crear_tabla()
        self._crear_pie()

    def _crear_encabezado(self):
        frame = tk.Frame(self.root, bg=self.COLOR_PRIMARIO, pady=12)
        frame.pack(fill="x")

        tk.Label(
            frame,
            text="🏢  Control de Visitantes",
            font=("Segoe UI", 18, "bold"),
            bg=self.COLOR_PRIMARIO,
            fg=self.COLOR_TEXTO,
        ).pack()

        tk.Label(
            frame,
            text="Registre y consulte los visitantes de la oficina",
            font=("Segoe UI", 10),
            bg=self.COLOR_PRIMARIO,
            fg="#BDC3C7",
        ).pack()

    def _crear_formulario(self):
        contenedor = tk.LabelFrame(
            self.root,
            text=" Nuevo Visitante ",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_FONDO,
            fg=self.COLOR_PRIMARIO,
            padx=16,
            pady=12,
            relief="groove",
            bd=2,
        )
        contenedor.pack(fill="x", padx=20, pady=(16, 6))

        # Variables de entrada
        self.var_cedula = tk.StringVar()
        self.var_nombre = tk.StringVar()
        self.var_motivo = tk.StringVar()

        campos = [
            ("Cédula:",          self.var_cedula,  False),
            ("Nombre completo:", self.var_nombre,  False),
            ("Motivo de visita:", self.var_motivo, False),
        ]

        for col, (etiqueta, variable, _) in enumerate(campos):
            tk.Label(
                contenedor,
                text=etiqueta,
                font=("Segoe UI", 9, "bold"),
                bg=self.COLOR_FONDO,
                fg=self.COLOR_PRIMARIO,
            ).grid(row=0, column=col * 2, sticky="w", padx=(0, 4))

            tk.Entry(
                contenedor,
                textvariable=variable,
                font=("Segoe UI", 10),
                width=22,
                relief="solid",
                bd=1,
            ).grid(row=1, column=col * 2, padx=(0, 20), pady=4)

        # Botones
        frame_botones = tk.Frame(contenedor, bg=self.COLOR_FONDO)
        frame_botones.grid(row=1, column=6, padx=(10, 0))

        tk.Button(
            frame_botones,
            text="✔  Registrar",
            command=self._registrar_visitante,
            font=("Segoe UI", 9, "bold"),
            bg=self.COLOR_BOTON_REG,
            fg=self.COLOR_TEXTO,
            activebackground="#1E8449",
            activeforeground=self.COLOR_TEXTO,
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=6,
        ).pack(side="left", padx=(0, 8))

        tk.Button(
            frame_botones,
            text="✖  Limpiar",
            command=self._limpiar_campos,
            font=("Segoe UI", 9, "bold"),
            bg=self.COLOR_BOTON_LIM,
            fg=self.COLOR_TEXTO,
            activebackground="#C0392B",
            activeforeground=self.COLOR_TEXTO,
            relief="flat",
            cursor="hand2",
            padx=12,
            pady=6,
        ).pack(side="left")

    def _crear_tabla(self):
        contenedor = tk.LabelFrame(
            self.root,
            text=" Visitantes Registrados ",
            font=("Segoe UI", 10, "bold"),
            bg=self.COLOR_FONDO,
            fg=self.COLOR_PRIMARIO,
            padx=16,
            pady=10,
            relief="groove",
            bd=2,
        )
        contenedor.pack(fill="both", expand=True, padx=20, pady=(6, 6))

        # Estilo del Treeview
        estilo = ttk.Style()
        estilo.theme_use("clam")
        estilo.configure(
            "Tabla.Treeview",
            background=self.COLOR_FILA_PAR,
            fieldbackground=self.COLOR_FILA_PAR,
            rowheight=26,
            font=("Segoe UI", 9),
        )
        estilo.configure(
            "Tabla.Treeview.Heading",
            background=self.COLOR_ACENTO,
            foreground=self.COLOR_TEXTO,
            font=("Segoe UI", 9, "bold"),
            relief="flat",
        )
        estilo.map("Tabla.Treeview", background=[("selected", "#AED6F1")])

        columnas = ("cedula", "nombre", "motivo")
        self.tabla = ttk.Treeview(
            contenedor,
            columns=columnas,
            show="headings",
            style="Tabla.Treeview",
        )

        # Cabeceras y anchos
        encabezados = {
            "cedula": ("Cédula",          120),
            "nombre": ("Nombre completo", 260),
            "motivo": ("Motivo de visita",300),
        }
        for col, (texto, ancho) in encabezados.items():
            self.tabla.heading(col, text=texto)
            self.tabla.column(col, width=ancho, anchor="center")

        # Scrollbar
        scroll = ttk.Scrollbar(contenedor, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scroll.set)

        self.tabla.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")

        # Tags de color para filas alternas
        self.tabla.tag_configure("par",   background=self.COLOR_FILA_PAR)
        self.tabla.tag_configure("impar", background=self.COLOR_FILA_IMPAR)

    def _crear_pie(self):
        self.lbl_total = tk.Label(
            self.root,
            text="Total de visitantes: 0",
            font=("Segoe UI", 9),
            bg=self.COLOR_PRIMARIO,
            fg="#BDC3C7",
            anchor="e",
            padx=16,
            pady=5,
        )
        self.lbl_total.pack(fill="x", side="bottom")

    # ──────────────────────────── acciones ────────────────────────────────

    def _registrar_visitante(self):
        cedula = self.var_cedula.get()
        nombre = self.var_nombre.get()
        motivo = self.var_motivo.get()

        exito, mensaje = self.servicio.agregar_visitante(cedula, nombre, motivo)

        if exito:
            self._actualizar_tabla()
            self._limpiar_campos()
            messagebox.showinfo("Registro exitoso", mensaje)
        else:
            messagebox.showwarning("Error de validación", mensaje)

    def _limpiar_campos(self):
        self.var_cedula.set("")
        self.var_nombre.set("")
        self.var_motivo.set("")

    def _actualizar_tabla(self):
        # Limpiar filas actuales
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        # Insertar todos los visitantes con filas alternas
        for i, visitante in enumerate(self.servicio.listar_visitantes()):
            tag = "par" if i % 2 == 0 else "impar"
            self.tabla.insert(
                "",
                "end",
                values=(visitante.cedula, visitante.nombre, visitante.motivo),
                tags=(tag,),
            )

        # Actualizar contador en el pie
        total = self.servicio.total_visitantes()
        self.lbl_total.config(text=f"Total de visitantes registrados: {total}")
