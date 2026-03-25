import tkinter as tk
import serial

# Configura el puerto serie
port = 'COM8'  # Cambia esto si tu Arduino está en otro puerto
baudrate = 9600

ser = serial.Serial(port, baudrate)

def encender_led():
    ser.write(b'b')  # Envía el comando para encender el LED
    print("LED Encendido")

def apagar_led():
    ser.write(b'a')  # Envía el comando para apagar el LED
    print("LED Apagado")

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Control de LED")

# Crear botones
boton_encender = tk.Button(ventana, text="Encender LED", command=encender_led)
boton_encender.pack(pady=10)

boton_apagar = tk.Button(ventana, text="Apagar LED", command=apagar_led)
boton_apagar.pack(pady=10)

# Iniciar el bucle de la interfaz
ventana.mainloop()

# Cerrar el puerto serie al finalizar
ser.close()