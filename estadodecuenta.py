import tkinter as tk
from datetime import datetime
from tkinter import simpledialog, messagebox

# Clase Cliente simplificada
class Cliente:
    def __init__(self, nombre, apellido, fecha_nacimiento, domicilio):
        self.nombre = nombre
        self.apellido = apellido
        self.fecha_nacimiento = fecha_nacimiento
        self.domicilio = domicilio

# Clase Cuenta simplificada
class Cuenta:
    def __init__(self, numero_cuenta):
        self.numero_cuenta = numero_cuenta
        self.saldo = 1000.0  # Saldo inicial

# Clase Movimiento
class Movimiento:
    def __init__(self, fecha, descripcion, cargo, abono, saldo):
        self.fecha = fecha
        self.descripcion = descripcion
        self.cargo = cargo
        self.abono = abono
        self.saldo = saldo

# Clase Estado de Cuenta
class EstadoDeCuenta:
    def __init__(self, cliente, cuenta):
        self.cliente = cliente
        self.cuenta = cuenta
        self.movimientos = []

    def agregar_movimiento(self, descripcion, cargo=0.0, abono=0.0):
        if cargo > 0 and self.cuenta.saldo < cargo:
            messagebox.showwarning("Saldo insuficiente", "No tienes suficiente saldo para este cargo.")
            return False
        if cargo > 0:
            self.cuenta.saldo -= cargo
        elif abono > 0:
            self.cuenta.saldo += abono

        movimiento = Movimiento(datetime.now().strftime("%Y-%m-%d"), descripcion, cargo, abono, self.cuenta.saldo)
        self.movimientos.append(movimiento)
        return True

def pedir_datos_cliente(root):
    nombre = simpledialog.askstring("Datos Cliente", "Nombre:", parent=root)
    apellido = simpledialog.askstring("Datos Cliente", "Apellido:", parent=root)
    fecha_nacimiento = simpledialog.askstring("Datos Cliente", "Fecha de nacimiento (YYYY-MM-DD):", parent=root)
    domicilio = simpledialog.askstring("Datos Cliente", "Domicilio:", parent=root)
    return Cliente(nombre, apellido, fecha_nacimiento, domicilio)

def pedir_numero_cuenta(root):
    return simpledialog.askstring("Cuenta", "Número de cuenta:", parent=root)

def pedir_movimiento(root):
    descripcion = simpledialog.askstring("Movimiento", "Descripción:", parent=root)
    if descripcion is None:
        return None, None, None  # Cancelar
    tipo = simpledialog.askstring("Movimiento", "Tipo (cargo/abono):", parent=root)
    if tipo not in ("cargo", "abono"):
        messagebox.showerror("Error", "Tipo inválido, debe ser 'cargo' o 'abono'")
        return pedir_movimiento(root)
    cantidad_str = simpledialog.askstring("Movimiento", "Cantidad:", parent=root)
    try:
        cantidad = float(cantidad_str)
        if cantidad <= 0:
            raise ValueError
    except:
        messagebox.showerror("Error", "Cantidad inválida, debe ser número positivo")
        return pedir_movimiento(root)

    if tipo == "cargo":
        return descripcion, cantidad, 0.0
    else:
        return descripcion, 0.0, cantidad

def mostrar_estado(estado):
    ventana = tk.Tk()
    ventana.title("Estado de Cuenta")
    ventana.geometry("900x700")  # Tamaño de la ventana (ancho x alto en pixeles)

    texto = tk.Text(ventana, width=100, height=40, font=("Consolas", 10))
    texto.pack(fill=tk.BOTH, expand=True)

    c = estado.cliente
    texto.insert(tk.END, f"Cliente:\nNombre: {c.nombre} {c.apellido}\nFecha de nacimiento: {c.fecha_nacimiento}\nDomicilio: {c.domicilio}\n\n")

    cuenta = estado.cuenta
    texto.insert(tk.END, f"Cuenta:\nNúmero: {cuenta.numero_cuenta}\nSaldo inicial: $1000.00\n\n")

    texto.insert(tk.END, f"{'Fecha':<12} {'Descripción':<30} {'Cargo':<10} {'Abono':<10} {'Saldo':<10}\n")
    texto.insert(tk.END, "-"*80 + "\n")

    for m in estado.movimientos:
        texto.insert(tk.END, f"{m.fecha:<12} {m.descripcion:<30} {m.cargo:<10.2f} {m.abono:<10.2f} {m.saldo:<10.2f}\n")

    texto.insert(tk.END, f"\nSaldo Final: ${estado.cuenta.saldo:.2f}\n")

    ventana.mainloop()

def main():
    root = tk.Tk()
    root.withdraw()  # Oculta la ventana principal

    cliente = pedir_datos_cliente(root)
    numero_cuenta = pedir_numero_cuenta(root)
    cuenta = Cuenta(numero_cuenta)
    estado = EstadoDeCuenta(cliente, cuenta)

    while True:
        resultado = pedir_movimiento(root)
        if resultado == (None, None, None):
            break  # Cancelar o terminar ingreso
        descripcion, cargo, abono = resultado
        exito = estado.agregar_movimiento(descripcion, cargo, abono)
        if not exito:
            continue
        seguir = messagebox.askyesno("Continuar", "¿Quieres agregar otro movimiento?")
        if not seguir:
            break

    mostrar_estado(estado)

if __name__ == "__main__":
    main()

