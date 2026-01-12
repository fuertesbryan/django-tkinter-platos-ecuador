"""
Interfaz de Escritorio para Administrar Platos Típicos de Ecuador
Usando Tkinter - Python
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import json
import os
from datetime import datetime

class PlatosTipicosApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Administrador de Platos Típicos de Ecuador")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # Archivo para almacenar datos
        self.archivo_datos = "platos_datos.json"
        self.platos = self.cargar_datos()
        
        # Configurar estilo
        self.configurar_estilos()
        
        # Crear interfaz
        self.crear_interfaz()
        
        # Cargar datos en la tabla
        self.actualizar_tabla()
    
    def configurar_estilos(self):
        """Configurar estilos personalizados"""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Estilos para botones
        style.configure('Action.TButton', 
                       font=('Arial', 10, 'bold'),
                       padding=10)
        
        # Estilos para labels
        style.configure('Title.TLabel',
                       font=('Arial', 16, 'bold'),
                       background='#667eea',
                       foreground='white',
                       padding=10)
    
    def crear_interfaz(self):
        """Crear la interfaz gráfica completa"""
        
        # TÍTULO
        frame_titulo = tk.Frame(self.root, bg='#667eea')
        frame_titulo.pack(fill='x', pady=(0, 10))
        
        titulo = tk.Label(frame_titulo, 
                         text="🍽️ PLATOS TÍPICOS DE ECUADOR",
                         font=('Arial', 18, 'bold'),
                         bg='#667eea',
                         fg='white',
                         pady=15)
        titulo.pack()
        
        # FRAME PRINCIPAL CON DOS COLUMNAS
        frame_principal = tk.Frame(self.root, bg='#f0f0f0')
        frame_principal.pack(fill='both', expand=True, padx=10, pady=5)
        
        # COLUMNA IZQUIERDA - Formulario
        self.crear_formulario(frame_principal)
        
        # COLUMNA DERECHA - Tabla
        self.crear_tabla(frame_principal)
        
        # FRAME INFERIOR - Botones de acción
        self.crear_botones_accion()
    
    def crear_formulario(self, parent):
        """Crear formulario de entrada de datos"""
        frame_form = tk.LabelFrame(parent, 
                                   text="Registro de Plato",
                                   font=('Arial', 12, 'bold'),
                                   bg='white',
                                   relief='raised',
                                   borderwidth=2)
        frame_form.grid(row=0, column=0, padx=(0, 10), pady=5, sticky='nsew')
        
        # Configurar grid
        parent.columnconfigure(0, weight=1)
        parent.columnconfigure(1, weight=2)
        parent.rowconfigure(0, weight=1)
        
        # Variables para los campos
        self.var_nombre = tk.StringVar()
        self.var_region = tk.StringVar()
        self.var_precio = tk.StringVar()
        self.var_tiempo = tk.StringVar()
        self.var_dificultad = tk.StringVar()
        self.var_vegetariano = tk.BooleanVar()
        
        # Campo: Nombre
        tk.Label(frame_form, text="Nombre del Plato:", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=0, column=0, sticky='w', padx=10, pady=5)
        tk.Entry(frame_form, textvariable=self.var_nombre, 
                width=30, font=('Arial', 10)).grid(
                    row=0, column=1, padx=10, pady=5)
        
        # Campo: Región
        tk.Label(frame_form, text="Región:", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=1, column=0, sticky='w', padx=10, pady=5)
        regiones = ['Costa', 'Sierra', 'Amazonía', 'Insular']
        combo_region = ttk.Combobox(frame_form, 
                                    textvariable=self.var_region,
                                    values=regiones,
                                    state='readonly',
                                    width=28)
        combo_region.grid(row=1, column=1, padx=10, pady=5)
        combo_region.current(0)
        
        # Campo: Descripción
        tk.Label(frame_form, text="Descripción:", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=2, column=0, sticky='nw', padx=10, pady=5)
        self.text_descripcion = scrolledtext.ScrolledText(
            frame_form, width=30, height=4, font=('Arial', 9))
        self.text_descripcion.grid(row=2, column=1, padx=10, pady=5)
        
        # Campo: Ingredientes
        tk.Label(frame_form, text="Ingredientes:", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=3, column=0, sticky='nw', padx=10, pady=5)
        self.text_ingredientes = scrolledtext.ScrolledText(
            frame_form, width=30, height=4, font=('Arial', 9))
        self.text_ingredientes.grid(row=3, column=1, padx=10, pady=5)
        
        # Campo: Precio
        tk.Label(frame_form, text="Precio (USD):", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=4, column=0, sticky='w', padx=10, pady=5)
        tk.Entry(frame_form, textvariable=self.var_precio, 
                width=15, font=('Arial', 10)).grid(
                    row=4, column=1, sticky='w', padx=10, pady=5)
        
        # Campo: Tiempo
        tk.Label(frame_form, text="Tiempo (min):", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=5, column=0, sticky='w', padx=10, pady=5)
        tk.Entry(frame_form, textvariable=self.var_tiempo, 
                width=15, font=('Arial', 10)).grid(
                    row=5, column=1, sticky='w', padx=10, pady=5)
        
        # Campo: Dificultad
        tk.Label(frame_form, text="Dificultad:", 
                bg='white', font=('Arial', 10, 'bold')).grid(
                    row=6, column=0, sticky='w', padx=10, pady=5)
        dificultades = ['Fácil', 'Media', 'Difícil']
        combo_dificultad = ttk.Combobox(frame_form,
                                        textvariable=self.var_dificultad,
                                        values=dificultades,
                                        state='readonly',
                                        width=28)
        combo_dificultad.grid(row=6, column=1, padx=10, pady=5)
        combo_dificultad.current(1)
        
        # Campo: Vegetariano
        check_vegetariano = tk.Checkbutton(frame_form,
                                          text="¿Es Vegetariano?",
                                          variable=self.var_vegetariano,
                                          bg='white',
                                          font=('Arial', 10, 'bold'))
        check_vegetariano.grid(row=7, column=1, sticky='w', padx=10, pady=10)
        
        # Botones del formulario
        frame_botones_form = tk.Frame(frame_form, bg='white')
        frame_botones_form.grid(row=8, column=0, columnspan=2, pady=15)
        
        btn_agregar = tk.Button(frame_botones_form,
                               text="➕ Agregar Plato",
                               command=self.agregar_plato,
                               bg='#28a745',
                               fg='white',
                               font=('Arial', 10, 'bold'),
                               padx=15,
                               pady=8,
                               cursor='hand2')
        btn_agregar.pack(side='left', padx=5)
        
        btn_limpiar = tk.Button(frame_botones_form,
                               text="🔄 Limpiar Campos",
                               command=self.limpiar_campos,
                               bg='#ffc107',
                               fg='black',
                               font=('Arial', 10, 'bold'),
                               padx=15,
                               pady=8,
                               cursor='hand2')
        btn_limpiar.pack(side='left', padx=5)
    
    def crear_tabla(self, parent):
        """Crear tabla para mostrar platos registrados"""
        frame_tabla = tk.LabelFrame(parent,
                                    text="Platos Registrados",
                                    font=('Arial', 12, 'bold'),
                                    bg='white',
                                    relief='raised',
                                    borderwidth=2)
        frame_tabla.grid(row=0, column=1, padx=0, pady=5, sticky='nsew')
        
        # Scrollbars
        scroll_y = ttk.Scrollbar(frame_tabla, orient='vertical')
        scroll_x = ttk.Scrollbar(frame_tabla, orient='horizontal')
        
        # Treeview
        self.tabla = ttk.Treeview(frame_tabla,
                                  columns=('nombre', 'region', 'precio', 
                                          'tiempo', 'dificultad', 'vegetariano'),
                                  show='headings',
                                  yscrollcommand=scroll_y.set,
                                  xscrollcommand=scroll_x.set,
                                  height=20)
        
        scroll_y.config(command=self.tabla.yview)
        scroll_x.config(command=self.tabla.xview)
        
        # Configurar columnas
        self.tabla.heading('nombre', text='Nombre')
        self.tabla.heading('region', text='Región')
        self.tabla.heading('precio', text='Precio')
        self.tabla.heading('tiempo', text='Tiempo')
        self.tabla.heading('dificultad', text='Dificultad')
        self.tabla.heading('vegetariano', text='Vegetariano')
        
        self.tabla.column('nombre', width=150)
        self.tabla.column('region', width=100)
        self.tabla.column('precio', width=80)
        self.tabla.column('tiempo', width=80)
        self.tabla.column('dificultad', width=100)
        self.tabla.column('vegetariano', width=100)
        
        # Empaquetar
        self.tabla.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scroll_y.pack(side='right', fill='y')
        scroll_x.pack(side='bottom', fill='x')
        
        # Evento de doble clic
        self.tabla.bind('<Double-1>', self.cargar_plato_seleccionado)
    
    def crear_botones_accion(self):
        """Crear botones de acción en la parte inferior"""
        frame_acciones = tk.Frame(self.root, bg='#f0f0f0')
        frame_acciones.pack(fill='x', padx=10, pady=10)
        
        btn_actualizar = tk.Button(frame_acciones,
                                  text="✏️ Actualizar Seleccionado",
                                  command=self.actualizar_plato,
                                  bg='#17a2b8',
                                  fg='white',
                                  font=('Arial', 10, 'bold'),
                                  padx=15,
                                  pady=10,
                                  cursor='hand2')
        btn_actualizar.pack(side='left', padx=5)
        
        btn_eliminar = tk.Button(frame_acciones,
                                text="🗑️ Eliminar Seleccionado",
                                command=self.eliminar_plato,
                                bg='#dc3545',
                                fg='white',
                                font=('Arial', 10, 'bold'),
                                padx=15,
                                pady=10,
                                cursor='hand2')
        btn_eliminar.pack(side='left', padx=5)
        
        btn_salir = tk.Button(frame_acciones,
                             text="❌ Salir",
                             command=self.salir_aplicacion,
                             bg='#6c757d',
                             fg='white',
                             font=('Arial', 10, 'bold'),
                             padx=15,
                             pady=10,
                             cursor='hand2')
        btn_salir.pack(side='right', padx=5)
    
    # MÉTODOS DE GESTIÓN DE DATOS
    
    def cargar_datos(self):
        """Cargar datos desde archivo JSON"""
        if os.path.exists(self.archivo_datos):
            try:
                with open(self.archivo_datos, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                return []
        return []
    
    def guardar_datos(self):
        """Guardar datos en archivo JSON"""
        with open(self.archivo_datos, 'w', encoding='utf-8') as f:
            json.dump(self.platos, f, ensure_ascii=False, indent=2)
    
    def agregar_plato(self):
        """Agregar un nuevo plato"""
        # Validar campos
        if not self.validar_campos():
            return
        
        plato = {
            'id': len(self.platos) + 1,
            'nombre': self.var_nombre.get(),
            'region': self.var_region.get(),
            'descripcion': self.text_descripcion.get('1.0', 'end-1c'),
            'ingredientes': self.text_ingredientes.get('1.0', 'end-1c'),
            'precio': float(self.var_precio.get()),
            'tiempo': int(self.var_tiempo.get()),
            'dificultad': self.var_dificultad.get(),
            'vegetariano': self.var_vegetariano.get(),
            'fecha_registro': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
        
        self.platos.append(plato)
        self.guardar_datos()
        self.actualizar_tabla()
        self.limpiar_campos()
        
        messagebox.showinfo("Éxito", "Plato agregado correctamente")
    
    def actualizar_plato(self):
        """Actualizar plato seleccionado"""
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", 
                                 "Seleccione un plato para actualizar")
            return
        
        if not self.validar_campos():
            return
        
        item = self.tabla.item(seleccion[0])
        nombre_actual = item['values'][0]
        
        for plato in self.platos:
            if plato['nombre'] == nombre_actual:
                plato['nombre'] = self.var_nombre.get()
                plato['region'] = self.var_region.get()
                plato['descripcion'] = self.text_descripcion.get('1.0', 'end-1c')
                plato['ingredientes'] = self.text_ingredientes.get('1.0', 'end-1c')
                plato['precio'] = float(self.var_precio.get())
                plato['tiempo'] = int(self.var_tiempo.get())
                plato['dificultad'] = self.var_dificultad.get()
                plato['vegetariano'] = self.var_vegetariano.get()
                break
        
        self.guardar_datos()
        self.actualizar_tabla()
        self.limpiar_campos()
        
        messagebox.showinfo("Éxito", "Plato actualizado correctamente")
    
    def eliminar_plato(self):
        """Eliminar plato seleccionado"""
        seleccion = self.tabla.selection()
        if not seleccion:
            messagebox.showwarning("Advertencia", 
                                 "Seleccione un plato para eliminar")
            return
        
        confirmacion = messagebox.askyesno("Confirmar", 
                                          "¿Está seguro de eliminar este plato?")
        if not confirmacion:
            return
        
        item = self.tabla.item(seleccion[0])
        nombre = item['values'][0]
        
        self.platos = [p for p in self.platos if p['nombre'] != nombre]
        
        self.guardar_datos()
        self.actualizar_tabla()
        self.limpiar_campos()
        
        messagebox.showinfo("Éxito", "Plato eliminado correctamente")
    
    def cargar_plato_seleccionado(self, event):
        """Cargar datos del plato seleccionado en el formulario"""
        seleccion = self.tabla.selection()
        if not seleccion:
            return
        
        item = self.tabla.item(seleccion[0])
        nombre = item['values'][0]
        
        for plato in self.platos:
            if plato['nombre'] == nombre:
                self.var_nombre.set(plato['nombre'])
                self.var_region.set(plato['region'])
                self.text_descripcion.delete('1.0', 'end')
                self.text_descripcion.insert('1.0', plato['descripcion'])
                self.text_ingredientes.delete('1.0', 'end')
                self.text_ingredientes.insert('1.0', plato['ingredientes'])
                self.var_precio.set(str(plato['precio']))
                self.var_tiempo.set(str(plato['tiempo']))
                self.var_dificultad.set(plato['dificultad'])
                self.var_vegetariano.set(plato['vegetariano'])
                break
    
    def actualizar_tabla(self):
        """Actualizar datos en la tabla"""
        # Limpiar tabla
        for item in self.tabla.get_children():
            self.tabla.delete(item)
        
        # Agregar datos
        for plato in self.platos:
            self.tabla.insert('', 'end', values=(
                plato['nombre'],
                plato['region'],
                f"${plato['precio']:.2f}",
                f"{plato['tiempo']} min",
                plato['dificultad'],
                "Sí" if plato['vegetariano'] else "No"
            ))
    
    def validar_campos(self):
        """Validar que los campos estén completos"""
        if not self.var_nombre.get():
            messagebox.showerror("Error", "Ingrese el nombre del plato")
            return False
        
        if not self.text_descripcion.get('1.0', 'end-1c').strip():
            messagebox.showerror("Error", "Ingrese la descripción")
            return False
        
        if not self.text_ingredientes.get('1.0', 'end-1c').strip():
            messagebox.showerror("Error", "Ingrese los ingredientes")
            return False
        
        try:
            precio = float(self.var_precio.get())
            if precio <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Ingrese un precio válido")
            return False
        
        try:
            tiempo = int(self.var_tiempo.get())
            if tiempo <= 0:
                raise ValueError
        except:
            messagebox.showerror("Error", "Ingrese un tiempo válido")
            return False
        
        return True
    
    def limpiar_campos(self):
        """Limpiar todos los campos del formulario"""
        self.var_nombre.set('')
        self.var_region.set('Costa')
        self.text_descripcion.delete('1.0', 'end')
        self.text_ingredientes.delete('1.0', 'end')
        self.var_precio.set('')
        self.var_tiempo.set('')
        self.var_dificultad.set('Media')
        self.var_vegetariano.set(False)
    
    def salir_aplicacion(self):
        """Salir de la aplicación"""
        if messagebox.askyesno("Salir", "¿Desea salir de la aplicación?"):
            self.root.quit()


def main():
    """Función principal"""
    root = tk.Tk()
    app = PlatosTipicosApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()