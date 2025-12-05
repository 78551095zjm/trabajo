import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  
import ttkbootstrap as ttk       
from ttkbootstrap.constants import *
from datetime import datetime    






catalogo = [
    {"nombre": "Camisa", "precio": 25.0, "imagen": "imagenes/camisa.png"},
    {"nombre": "Jeans", "precio": 40.0, "imagen": "imagenes/jeans.png"},
    {"nombre": "Suéter", "precio": 35.0, "imagen": "imagenes/sueter.png"},
    {"nombre": "Tenis", "precio": 50.0, "imagen": "imagenes/tenis.png"},
]

carrito = []  
compras_realizadas = []  


imagenes_catalogo = []





def agregar_al_carrito(index):
    producto = catalogo[index]
    carrito.append(producto)
    lista_carrito.insert(tk.END, f"{producto['nombre']} - ${producto['precio']:.2f}")
    actualizar_total()  


def eliminar_del_carrito():
    seleccion = lista_carrito.curselection()
    if seleccion:
        index = seleccion[0]
        carrito.pop(index)
        lista_carrito.delete(index)
        actualizar_total()
    else:
        messagebox.showwarning("Error", "Selecciona un producto para eliminar.")


def limpiar_carrito():
    carrito.clear()
    lista_carrito.delete(0, tk.END)
    actualizar_total()


def actualizar_total():
    total = sum(item["precio"] for item in carrito)
    label_total.config(text=f"Total: ${total:.2f}")


def comprar():
    if not carrito:
        messagebox.showwarning("Carrito vacío", "No hay productos en el carrito para comprar.")
        return
    compra = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  
        "productos": carrito.copy(),
        "total": sum(item["precio"] for item in carrito)
    }
    compras_realizadas.append(compra)
    messagebox.showinfo("Compra realizada", f"Has comprado {len(carrito)} producto(s).")
    limpiar_carrito()


def mostrar_compras():
    if not compras_realizadas:
        messagebox.showinfo("Tus Compras", "No has realizado ninguna compra todavía.")
        return
    ventana_compras = tk.Toplevel(ventana)
    ventana_compras.title("🛒 Tus Compras")
    ventana_compras.geometry("500x500")

    
    for compra in compras_realizadas:
        ttk.Label(ventana_compras, text=f"Fecha: {compra['fecha']}", font=("Arial", 12, "bold")).pack(pady=5)
        lista = tk.Listbox(ventana_compras, width=50, height=5)
        lista.pack(padx=10, pady=5)
        for prod in compra['productos']:
            lista.insert(tk.END, f"{prod['nombre']} - ${prod['precio']:.2f}")
        ttk.Label(ventana_compras, text=f"Total: ${compra['total']:.2f}", font=("Arial", 12, "bold")).pack(pady=5)
        ttk.Separator(ventana_compras).pack(fill='x', pady=5)


ventana = ttk.Window(themename="superhero")  
ventana.title("🛍️ Tienda de Ropa Detallada")
ventana.geometry("900x600")


ttk.Label(ventana, text="🛍️ Tienda de Ropa", font=("Arial", 24, "bold")).pack(pady=10)


frame_catalogo = ttk.Frame(ventana)  
frame_catalogo.pack(side=tk.LEFT, padx=20, pady=10, fill=tk.Y)

frame_carrito = ttk.Frame(ventana)  
frame_carrito.pack(side=tk.RIGHT, padx=20, pady=10, fill=tk.Y)


ttk.Label(frame_catalogo, text="Catálogo", font=("Arial", 18, "bold")).pack(pady=5)


canvas = tk.Canvas(frame_catalogo, width=400, height=500)
scrollbar = ttk.Scrollbar(frame_catalogo, orient="vertical", command=canvas.yview)
scrollable_frame = ttk.Frame(canvas)


scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side=tk.LEFT)
scrollbar.pack(side=tk.RIGHT, fill=tk.Y)


for idx, prod in enumerate(catalogo):

    
    frame_prod = ttk.Frame(scrollable_frame, relief="raised", padding=5)
    frame_prod.pack(pady=5, fill=tk.X)

    
    try:
        img = Image.open(prod["imagen"])
        img = img.resize((80, 80))
        img_tk = ImageTk.PhotoImage(img)
        imagenes_catalogo.append(img_tk)  
        lbl_img = ttk.Label(frame_prod, image=img_tk)
        lbl_img.pack(side=tk.LEFT)
    except Exception as e:
        lbl_img = ttk.Label(frame_prod, text="[Imagen no disponible]", width=12)
        lbl_img.pack(side=tk.LEFT)
        print(f"No se pudo cargar {prod['imagen']}: {e}")

    
    lbl_text = ttk.Label(frame_prod, text=f"{prod['nombre']}\n${prod['precio']:.2f}", font=("Arial", 12))
    lbl_text.pack(side=tk.LEFT, padx=10)

    
    ttk.Button(frame_prod, text="Agregar", bootstyle=SUCCESS, command=lambda i=idx: agregar_al_carrito(i))\
        .pack(side=tk.RIGHT, padx=10)


ttk.Label(frame_carrito, text="Carrito", font=("Arial", 18, "bold")).pack(pady=5)
lista_carrito = tk.Listbox(frame_carrito, width=40, height=15, font=("Arial", 12))
lista_carrito.pack()


ttk.Button(frame_carrito, text="Eliminar", bootstyle=DANGER, command=eliminar_del_carrito).pack(pady=5)
ttk.Button(frame_carrito, text="Limpiar", bootstyle=INFO, command=limpiar_carrito).pack(pady=5)
ttk.Button(frame_carrito, text="Comprar", bootstyle=SUCCESS, command=comprar).pack(pady=5)
ttk.Button(frame_carrito, text="Tus Compras", bootstyle=PRIMARY, command=mostrar_compras).pack(pady=5)


label_total = ttk.Label(frame_carrito, text="Total: $0.00", font=("Arial", 16, "bold"))
label_total.pack(pady=10)


ventana.mainloop()
