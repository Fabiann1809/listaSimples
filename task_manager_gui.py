import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from task_linked_list import TaskLinkedList

class TaskManagerGUI:
    COLORS = {
        "bg_dark": "#1a1a2e", "bg_panel": "#16213e", "bg_card": "#0f3460",
        "accent": "#e94560", "accent_hover": "#ff6b81", "text_primary": "#ffffff",
        "text_secondary": "#a8b2d1", "success": "#2ecc71", "warning": "#f39c12",
        "danger": "#e74c3c", "priority_alta": "#e74c3c", "priority_media": "#f39c12",
        "priority_baja": "#2ecc71", "completed_bg": "#1e3a2f", "pending_bg": "#3a1e2f",
        "btn_primary": "#e94560", "btn_complete": "#2ecc71", "btn_delete": "#e74c3c",
        "btn_search": "#3498db", "input_bg": "#233554", "input_border": "#4a6fa5",
    }

    def __init__(self):
        self._task_list = TaskLinkedList()
        self._root = tk.Tk()
        self._root.title("Gestor de Tareas Pendientes")
        self._root.geometry("960x650")
        self._root.minsize(900, 600)
        self._root.configure(bg=self.COLORS["bg_dark"])

        self._setup_styles()
        self._build_header()
        self._build_main_content()
        self._build_status_bar()
        self._current_filter = "all"

    def _setup_styles(self):
        self._style = ttk.Style()
        self._style.theme_use("clam")
        
        self._style.configure("Task.Treeview", background=self.COLORS["bg_panel"],
                              foreground=self.COLORS["text_primary"], fieldbackground=self.COLORS["bg_panel"],
                              borderwidth=0, rowheight=32, font=("Segoe UI", 10))
        self._style.configure("Task.Treeview.Heading", background=self.COLORS["bg_card"],
                              foreground=self.COLORS["text_primary"], borderwidth=0, font=("Segoe UI", 10, "bold"))
        self._style.map("Task.Treeview", background=[("selected", self.COLORS["accent"])],
                        foreground=[("selected", self.COLORS["text_primary"])])

    def _build_header(self):
        header = tk.Frame(self._root, bg=self.COLORS["bg_card"], height=60)
        header.pack(fill=tk.X, padx=0, pady=0)
        header.pack_propagate(False)

        tk.Label(header, text="📋  GESTOR DE TAREAS PENDIENTES", font=("Segoe UI", 16, "bold"),
                 fg=self.COLORS["text_primary"], bg=self.COLORS["bg_card"]).pack(side=tk.LEFT, padx=20, pady=10)
        tk.Label(header, text="Lista Enlazada Simple", font=("Segoe UI", 10),
                 fg=self.COLORS["text_secondary"], bg=self.COLORS["bg_card"]).pack(side=tk.RIGHT, padx=20, pady=10)

    def _build_main_content(self):
        main_frame = tk.Frame(self._root, bg=self.COLORS["bg_dark"])
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        self._build_left_panel(main_frame)
        self._build_right_panel(main_frame)

    def _build_left_panel(self, parent):
        left = tk.Frame(parent, bg=self.COLORS["bg_panel"], width=280)
        left.pack(side=tk.LEFT, fill=tk.Y, padx=(0, 10))
        left.pack_propagate(False)

        self._build_section_label(left, "➕  AGREGAR TAREA")
        tk.Label(left, text="Descripción:", font=("Segoe UI", 9), fg=self.COLORS["text_secondary"],
                 bg=self.COLORS["bg_panel"]).pack(anchor=tk.W, padx=15, pady=(5, 2))

        self._description_entry = tk.Entry(left, font=("Segoe UI", 10), bg=self.COLORS["input_bg"],
                                         fg=self.COLORS["text_primary"], insertbackground=self.COLORS["text_primary"],
                                         relief=tk.FLAT, highlightthickness=1,
                                         highlightcolor=self.COLORS["accent"], highlightbackground=self.COLORS["input_border"])
        self._description_entry.pack(fill=tk.X, padx=15, pady=(0, 8))
        self._description_entry.bind("<Return>", lambda e: self._add_task())

        tk.Label(left, text="Prioridad:", font=("Segoe UI", 9), fg=self.COLORS["text_secondary"],
                 bg=self.COLORS["bg_panel"]).pack(anchor=tk.W, padx=15, pady=(0, 2))

        self._priority_var = tk.StringVar(value="media")
        priority_frame = tk.Frame(left, bg=self.COLORS["bg_panel"])
        priority_frame.pack(fill=tk.X, padx=15, pady=(0, 10))

        for text, value, color in [("Alta", "alta", self.COLORS["priority_alta"]),
                                   ("Media", "media", self.COLORS["priority_media"]),
                                   ("Baja", "baja", self.COLORS["priority_baja"])]:
            tk.Radiobutton(priority_frame, text=text, variable=self._priority_var, value=value,
                           font=("Segoe UI", 9), fg=color, bg=self.COLORS["bg_panel"],
                           selectcolor=self.COLORS["bg_dark"], activebackground=self.COLORS["bg_panel"],
                           activeforeground=color).pack(side=tk.LEFT, padx=(0, 10))

        self._create_button(left, "Agregar Tarea", self.COLORS["btn_primary"], self._add_task)
        self._build_separator(left)
        
        self._build_section_label(left, "⚡  ACCIONES")
        self._create_button(left, "✅  Completar Tarea", self.COLORS["btn_complete"], self._complete_task)
        self._create_button(left, "🗑️  Eliminar Tarea", self.COLORS["btn_delete"], self._delete_task)
        self._create_button(left, "🔍  Buscar por ID", self.COLORS["btn_search"], self._search_by_id)
        self._create_button(left, "🔎  Buscar por Palabra", self.COLORS["btn_search"], self._search_by_keyword)
        
        self._build_separator(left)
        
        self._build_section_label(left, "📂  FILTROS")
        self._filter_var = tk.StringVar(value="all")
        for text, value in [("Todas", "all"), ("Pendientes", "pending"), ("Completadas", "completed")]:
            tk.Radiobutton(left, text=text, variable=self._filter_var, value=value, font=("Segoe UI", 10),
                           fg=self.COLORS["text_primary"], bg=self.COLORS["bg_panel"],
                           selectcolor=self.COLORS["bg_dark"], activebackground=self.COLORS["bg_panel"],
                           activeforeground=self.COLORS["accent"], command=self._apply_filter).pack(anchor=tk.W, padx=15, pady=2)

    def _build_right_panel(self, parent):
        right = tk.Frame(parent, bg=self.COLORS["bg_dark"])
        right.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self._next_task_frame = tk.Frame(right, bg=self.COLORS["bg_card"], height=55)
        self._next_task_frame.pack(fill=tk.X, pady=(0, 10))
        self._next_task_frame.pack_propagate(False)

        tk.Label(self._next_task_frame, text="▶  Siguiente tarea pendiente:", font=("Segoe UI", 9, "bold"),
                 fg=self.COLORS["text_secondary"], bg=self.COLORS["bg_card"]).pack(side=tk.LEFT, padx=15)
        self._next_task_label = tk.Label(self._next_task_frame, text="No hay tareas pendientes",
                                         font=("Segoe UI", 11, "bold"), fg=self.COLORS["accent"], bg=self.COLORS["bg_card"])
        self._next_task_label.pack(side=tk.LEFT, padx=10)

        table_frame = tk.Frame(right, bg=self.COLORS["bg_panel"])
        table_frame.pack(fill=tk.BOTH, expand=True)

        scrollbar = ttk.Scrollbar(table_frame, orient=tk.VERTICAL)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self._tree = ttk.Treeview(table_frame, columns=("id", "description", "priority", "status"),
                                  show="headings", style="Task.Treeview", yscrollcommand=scrollbar.set)
        scrollbar.config(command=self._tree.yview)

        self._tree.heading("id", text="ID")
        self._tree.heading("description", text="Descripción")
        self._tree.heading("priority", text="Prioridad")
        self._tree.heading("status", text="Estado")

        self._tree.column("id", width=50, anchor=tk.CENTER)
        self._tree.column("description", width=300, anchor=tk.W)
        self._tree.column("priority", width=100, anchor=tk.CENTER)
        self._tree.column("status", width=120, anchor=tk.CENTER)
        self._tree.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)

        self._tree.tag_configure("alta", background="#3d1f28", foreground=self.COLORS["priority_alta"])
        self._tree.tag_configure("media", background="#3d3320", foreground=self.COLORS["priority_media"])
        self._tree.tag_configure("baja", background="#1f3d28", foreground=self.COLORS["priority_baja"])
        self._tree.tag_configure("completed", background=self.COLORS["completed_bg"], foreground="#7fad90")

        stats_frame = tk.Frame(right, bg=self.COLORS["bg_card"], height=40)
        stats_frame.pack(fill=tk.X, pady=(10, 0))
        stats_frame.pack_propagate(False)

        self._stats_label = tk.Label(stats_frame, text="Tareas: 0  |  Pendientes: 0  |  Completadas: 0",
                                     font=("Segoe UI", 10), fg=self.COLORS["text_secondary"], bg=self.COLORS["bg_card"])
        self._stats_label.pack(pady=8)

    def _build_status_bar(self):
        self._status_bar = tk.Label(self._root, text="Listo. Agregue una tarea para comenzar.", font=("Segoe UI", 9),
                                    fg=self.COLORS["text_secondary"], bg=self.COLORS["bg_dark"], anchor=tk.W)
        self._status_bar.pack(fill=tk.X, padx=10, pady=(0, 5))

    def _build_section_label(self, parent, text):
        tk.Label(parent, text=text, font=("Segoe UI", 10, "bold"), fg=self.COLORS["accent"],
                 bg=self.COLORS["bg_panel"]).pack(anchor=tk.W, padx=15, pady=(15, 5))

    def _build_separator(self, parent):
        tk.Frame(parent, bg=self.COLORS["input_border"], height=1).pack(fill=tk.X, padx=15, pady=10)

    def _create_button(self, parent, text, color, command):
        btn = tk.Button(parent, text=text, font=("Segoe UI", 10, "bold"), fg=self.COLORS["text_primary"], bg=color,
                        activebackground=self.COLORS["accent_hover"], activeforeground=self.COLORS["text_primary"],
                        relief=tk.FLAT, cursor="hand2", command=command, pady=6)
        btn.pack(fill=tk.X, padx=15, pady=3)
        btn.bind("<Enter>", lambda e: btn.configure(bg=self._lighten_color(color)))
        btn.bind("<Leave>", lambda e: btn.configure(bg=color))
        return btn

    def _lighten_color(self, hex_color: str) -> str:
        hex_color = hex_color.lstrip("#")
        r, g, b = min(255, int(hex_color[0:2], 16) + 30), min(255, int(hex_color[2:4], 16) + 30), min(255, int(hex_color[4:6], 16) + 30)
        return f"#{r:02x}{g:02x}{b:02x}"

    def _set_status(self, message: str):
        self._status_bar.config(text=message)

    def _refresh_table(self):
        for item in self._tree.get_children():
            self._tree.delete(item)

        filter_value = self._filter_var.get()
        if filter_value == "pending":
            tasks = self._task_list.get_pending_tasks()
        elif filter_value == "completed":
            tasks = self._task_list.get_completed_tasks()
        else:
            tasks = self._task_list.get_all_tasks()

        for task in tasks:
            status_text = "✅ Completada" if task.completed else "⏳ Pendiente"
            tag = "completed" if task.completed else task.priority
            self._tree.insert("", tk.END, values=(task.task_id, task.description, task.priority.capitalize(), status_text), tags=(tag,))

        next_pending = self._task_list.get_next_pending()
        if next_pending:
            self._next_task_label.config(text=f'"{next_pending.description}" ({next_pending.priority.capitalize()})', fg=self.COLORS["accent"])
        else:
            self._next_task_label.config(text="No hay tareas pendientes", fg=self.COLORS["text_secondary"])

        self._stats_label.config(text=f"Tareas: {self._task_list.size}  |  Pendientes: {len(self._task_list.get_pending_tasks())}  |  Completadas: {len(self._task_list.get_completed_tasks())}")

    def _add_task(self):
        description = self._description_entry.get().strip()
        if not description:
            messagebox.showwarning("Campo vacío", "Por favor, ingrese una descripción.")
            return

        priority = self._priority_var.get()
        self._task_list.add_by_priority(description, priority)
        self._description_entry.delete(0, tk.END)
        self._refresh_table()
        self._set_status(f'Tarea "{description}" agregada.')

    def _complete_task(self):
        selected = self._tree.selection()
        if not selected:
            messagebox.showwarning("Sin selección", "Seleccione una tarea.")
            return

        task_id = int(self._tree.item(selected[0])["values"][0])
        node = self._task_list.search_by_id(task_id)
        
        if node and node.completed:
            messagebox.showinfo("Ya completada", f"La tarea ID {task_id} ya está completada.")
            return

        if self._task_list.complete_task(task_id):
            self._refresh_table()
            self._set_status(f"Tarea ID {task_id} completada.")
        else:
            messagebox.showerror("Error", "Error al completar tarea.")

    def _delete_task(self):
        selected = self._tree.selection()
        if not selected:
            messagebox.showwarning("Sin selección", "Seleccione una tarea.")
            return

        task_id = int(self._tree.item(selected[0])["values"][0])
        description = self._tree.item(selected[0])["values"][1]

        if not messagebox.askyesno("Confirmar", f'¿Eliminar "{description}"?'):
            return

        if self._task_list.remove_by_id(task_id):
            self._refresh_table()
            self._set_status(f'Tarea "{description}" eliminada.')
        else:
            messagebox.showerror("Error", "No se pudo eliminar la tarea.")

    def _search_by_id(self):
        task_id_str = simpledialog.askstring("Buscar", "ID de la tarea:", parent=self._root)
        if not task_id_str: return

        try:
            task_id = int(task_id_str)
        except ValueError:
            messagebox.showerror("Error", "El ID debe ser número.")
            return

        node = self._task_list.search_by_id(task_id)
        if node:
            status = "Completada ✅" if node.completed else "Pendiente ⏳"
            messagebox.showinfo("Encontrada", f"ID: {node.task_id}\nDesc: {node.description}\nPrioridad: {node.priority}\nEstado: {status}")
            self._highlight_task_in_tree(task_id)
            self._set_status(f"Tarea ID {task_id} encontrada.")
        else:
            messagebox.showinfo("No encontrada", "Tarea no encontrada.")
            self._set_status(f"Tarea ID {task_id} no encontrada.")

    def _search_by_keyword(self):
        keyword = simpledialog.askstring("Buscar", "Palabra clave:", parent=self._root)
        if not keyword: return

        results = self._task_list.search_by_keyword(keyword)
        if results:
            text = "\n".join(f"• [ID:{t.task_id}] {t.description} ({t.priority})" for t in results)
            messagebox.showinfo("Resultados", f'Encontradas:\n\n{text}')
            self._set_status(f'{len(results)} encontrada(s).')
        else:
            messagebox.showinfo("Sin resultados", "No hay coincidencias.")
            self._set_status('Sin resultados.')

    def _apply_filter(self):
        self._refresh_table()
        self._set_status("Filtro aplicado.")

    def _highlight_task_in_tree(self, task_id: int):
        for item in self._tree.get_children():
            if int(self._tree.item(item)["values"][0]) == task_id:
                self._tree.selection_set(item)
                self._tree.see(item)
                break

    def run(self):
        self._root.update_idletasks()
        x = (self._root.winfo_screenwidth() // 2) - (self._root.winfo_width() // 2)
        y = (self._root.winfo_screenheight() // 2) - (self._root.winfo_height() // 2)
        self._root.geometry(f"+{x}+{y}")
        self._root.mainloop()
