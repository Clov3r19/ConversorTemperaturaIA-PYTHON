import tkinter as tk
from tkinter import messagebox

def convertir():
    try:
        celsius = float(entry_celsius.get())
        fahrenheit = (celsius * 9/5) + 32
        lbl_resultado.config(text=f"Resultado: {fahrenheit:.2f} °F")
    except:
        messagebox.showerror("Error", "Ingresa un valor numérico válido")

# Ventana
ventana = tk.Tk()
ventana.title("🌡️ Conversor Celsius → Fahrenheit")
ventana.geometry("350x200")
ventana.configure(bg="white")

# Título
lbl_titulo = tk.Label(ventana, text="Conversor de Temperatura", font=("Segoe UI", 14, "bold"), bg="white")
lbl_titulo.pack(pady=10)

# Entrada
frame = tk.Frame(ventana, bg="white")
frame.pack(pady=5)

lbl_celsius = tk.Label(frame, text="Ingresa °C:", font=("Segoe UI", 11), bg="white")
lbl_celsius.grid(row=0, column=0, padx=5)

entry_celsius = tk.Entry(frame, font=("Segoe UI", 11))
entry_celsius.grid(row=0, column=1)

# Botón
btn_convertir = tk.Button(ventana, text="Convertir", font=("Segoe UI", 11), bg="lightblue", command=convertir)
btn_convertir.pack(pady=10)

# Resultado
lbl_resultado = tk.Label(ventana, text="Resultado: ", font=("Segoe UI", 12, "italic"), bg="white")
lbl_resultado.pack(pady=5)

ventana.mainloop()

