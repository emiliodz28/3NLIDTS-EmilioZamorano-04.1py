# -- coding: utf-8 --
## 3NLIDTS-EmilioZamorano-04Python Mejorado
## Formulario de registro con mejoras innovadoras y sin acentos

import tkinter as tk
from tkinter import messagebox
import csv
import os
from datetime import datetime

# --- Variables globales ---
contador = 0

# --- Funciones ---
def limpiar_campos():
    tbNombre.delete(0, tk.END)
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)
    lblInfo.config(text="Campos limpios", fg="blue")

def validar_datos(nombres, apellidos, edad, estatura, telefono):
    if not nombres or not apellidos:
        messagebox.showerror("Error", "Nombre y apellidos son obligatorios")
        return False
    if not edad.isdigit():
        messagebox.showerror("Error", "La edad debe ser un numero")
        return False
    if not estatura.replace(".", "", 1).isdigit():
        messagebox.showerror("Error", "La estatura debe ser un numero (ejemplo: 1.75)")
        return False
    if not telefono.isdigit():
        messagebox.showerror("Error", "El telefono debe contener solo numeros")
        return False
    return True

def guardar_valores(event=None):
    global contador
    nombres = tbNombre.get()
    apellidos = tbApellidos.get()
    edad = tbEdad.get()
    estatura = tbEstatura.get()
    telefono = tbTelefono.get()
    genero = "Hombre" if var_genero.get() == 1 else "Mujer" if var_genero.get() == 2 else ""

    if not validar_datos(nombres, apellidos, edad, estatura, telefono):
        return

    # Obtener hora del registro
    hora_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Guardar en CSV
    archivo_existe = os.path.isfile("datos.csv")
    with open("datos.csv", "a", newline="", encoding="utf-8") as archivo:
        writer = csv.writer(archivo)
        if not archivo_existe:
            writer.writerow(["Nombres", "Apellidos", "Edad", "Estatura", "Telefono", "Genero", "Hora"])
        writer.writerow([nombres, apellidos, edad, estatura, telefono, genero, hora_registro])

    contador += 1
    lblInfo.config(text=f"Registro #{contador} guardado con exito", fg="green")
    messagebox.showinfo("Informacion", f"Datos guardados:\n{nombres} {apellidos}, {edad} anios\nHora: {hora_registro}")

    # Agregar al historial en pantalla
    historial_text.insert(tk.END, f"{contador}. {nombres} {apellidos}, {edad} anios, {estatura} m, {telefono}, {genero}, {hora_registro}\n")
    historial_text.see(tk.END)  # scroll automático al final

    limpiar_campos()

# --- Ventana ---
ventana = tk.Tk()
ventana.geometry("600x600")
ventana.title("Formulario V0.03 Mejorado con Historial")
ventana.config(bg="#f4f4f9")

# Variable para RadioButton
var_genero = tk.IntVar(value=0)

# --- Diseño con grid ---
labels = ["Nombre", "Apellidos", "Telefono", "Edad", "Estatura", "Genero"]
for i, txt in enumerate(labels):
    tk.Label(ventana, text=txt + ":", font=("Arial", 10, "bold"), bg="#f4f4f9").grid(row=i, column=0, padx=10, pady=5, sticky="e")

tbNombre = tk.Entry(ventana); tbNombre.grid(row=0, column=1, padx=10, pady=5)
tbApellidos = tk.Entry(ventana); tbApellidos.grid(row=1, column=1, padx=10, pady=5)
tbTelefono = tk.Entry(ventana); tbTelefono.grid(row=2, column=1, padx=10, pady=5)
tbEdad = tk.Entry(ventana); tbEdad.grid(row=3, column=1, padx=10, pady=5)
tbEstatura = tk.Entry(ventana); tbEstatura.grid(row=4, column=1, padx=10, pady=5)

rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1, bg="#f4f4f9")
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2, bg="#f4f4f9")
rbHombre.grid(row=5, column=1, sticky="w")
rbMujer.grid(row=5, column=1, sticky="e")

# --- Botones ---
btnGuardar = tk.Button(ventana, text="Guardar (Ctrl+S)", command=guardar_valores, bg="#4CAF50", fg="white", width=20)
btnGuardar.grid(row=6, column=0, columnspan=2, pady=10)

btnBorrar = tk.Button(ventana, text="Borrar valores (Ctrl+R)", command=limpiar_campos, bg="#f44336", fg="white", width=20)
btnBorrar.grid(row=7, column=0, columnspan=2, pady=5)

# --- Label de informacion dinamica ---
lblInfo = tk.Label(ventana, text="", fg="blue", bg="#f4f4f9", font=("Arial", 9, "italic"))
lblInfo.grid(row=8, column=0, columnspan=2, pady=10)

# --- Historial ---
tk.Label(ventana, text="Historial de registros:", font=("Arial", 10, "bold"), bg="#f4f4f9").grid(row=9, column=0, columnspan=2)
historial_text = tk.Text(ventana, height=10, width=70, wrap="word")
historial_text.grid(row=10, column=0, columnspan=2, padx=10, pady=5)

# --- Atajos de teclado ---
ventana.bind("<Control-s>", guardar_valores)
ventana.bind("<Control-r>", lambda event: limpiar_campos())

# --- Main loop ---
ventana.mainloop()


