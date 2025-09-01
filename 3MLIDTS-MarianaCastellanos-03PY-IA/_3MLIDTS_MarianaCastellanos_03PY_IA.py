import tkinter as tk
from tkinter import messagebox

def calcular_temps():

    valores = [txtCelsius.get(), txtFahrenheit.get(), txtKelvin.get()]
    llenos = sum(1 for v in valores if v.strip() != "")

    if llenos == 0:
        messagebox.showwarning("Advertencia", "Ingrese un valor en una casilla")
        return
    elif llenos > 1:
        messagebox.showwarning("Advertencia", "Ingrese el valor en SOLO una casilla")
        return
    
    try:
        #print("Se cumple la condicional")
        if txtCelsius.get():
           ce = float(txtCelsius.get())
           fa = (ce * 9 / 5) + 32
           kel = ce + 273.15



           txtFahrenheit.delete(0, tk.END)
           txtFahrenheit.insert(0, str(round(fa, 2)))
           txtKelvin.delete(0, tk.END)
           txtKelvin.insert(0, str(round(kel, 2)))
         
        elif txtFahrenheit.get():
            fa = float(txtFahrenheit.get())
            ce = (fa - 32) * 5 / 9
            kel = (fa - 32)* 5 / 9 + 273.15

            txtCelsius.delete(0, tk.END)
            txtCelsius.insert(0, str(round(ce, 2)))
            txtKelvin.delete(0, tk.END)
            txtKelvin.insert(0, str(round(kel, 2)))

        elif txtKelvin.get():
            kel = float(txtKelvin.get())
            ce = kel - 273.15
            fa = (ce * 9 / 5) + 32

            txtCelsius.delete(0, tk.END)
            txtCelsius.insert(0, str(round(ce, 2)))
            txtFahrenheit.delete(0, tk.END)
            txtFahrenheit.insert(0, str(round(fa, 2)))


    except ValueError:
           messagebox.showerror("Error", "Ingresa un numero valido")
    


def limpiar():
    txtCelsius.delete(0, tk.END)
    txtKelvin.delete(0, tk.END)
    txtFahrenheit.delete(0, tk.END)
    #messagebox.showinfo("Limpiando...", "Se borraron los valores de los campos.")
    messagebox.showinfo(message = "Limpiar", title = "Borraste los valores de las entradas WASA")

ventana = tk.Tk()
ventana.title("Conversor Basico de Temperaturas")

#Etiquetas
lblCelsius = tk.Label(ventana, text = "Celsius")
lblCelsius.grid(row=0, column=0, padx=10, pady=10)

lblFahrenheit = tk.Label(ventana, text="Fahrenheit")
lblFahrenheit.grid(row=1, column=0, padx=10, pady=10)

lblKelvin = tk.Label(ventana, text = "Kelvin")
lblKelvin.grid(row=2, column=0, padx=10, pady=10)

tk.Label(ventana, text="Celsius: ").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Fahrenheit: ").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Kelvin: ").grid(row=2, column=0, padx=10, pady=10)

#Entradas
txtCelsius = tk.Entry(ventana)
txtFahrenheit = tk.Entry(ventana)
txtKelvin = tk.Entry(ventana)

txtCelsius.grid(row=0, column=1, padx=10, pady=10)
txtFahrenheit.grid(row= 1, column=1, padx=10, pady=10)
txtKelvin.grid(row=2, column=1, padx=10, pady=10)

#Botones
btn_calcular = tk.Button(ventana, text="Calcular", command=calcular_temps)
btn_limpiar = tk.Button(ventana, text="Limpiar", command=limpiar)

btn_calcular.grid(row=3, column=0, columnspan=2, pady=10)
btn_limpiar.grid(row=4, column=0, columnspan=2, pady=10)

#Ejecucion
ventana.mainloop()

