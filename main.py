from ba_modul import ba_format_ido
from datetime import datetime
from ba_idozito import BAIdozito
import tkinter as tk

def start_timer():
    seconds = entry.get()
    if seconds.isdigit():
        timer.indit(int(seconds))
        inditas_ido = datetime.now().strftime("%Y.%m.%d. %H:%M:%S")
        inditas_label.config(text=f"Indítás ideje: {inditas_ido}")
        beallitott_ido = ba_format_ido(int(seconds))
        datum_ido = f"{inditas_ido}|{beallitott_ido}"
        memoria_lista.append(datum_ido)
        if len(memoria_lista) > 3:
            memoria_lista.pop(0)
        frissit_memoria()
    else:
        label.config(text="Adj meg egy számot!")

def frissit_memoria():
    for widget in memoria_frame.winfo_children():
        widget.destroy()

    tk.Label(memoria_frame, text="Memória:", font=("Arial", 10, "bold")).pack(anchor="w")

    for elem in reversed(memoria_lista):
        ido_darabok = elem.split("|")
        datum = ido_darabok[0]
        ido_szoveg = ido_darabok[1]
        sor = tk.Frame(memoria_frame)
        sor.pack(anchor="w")
        tk.Label(sor, text=f"{datum} ", font=("Arial", 10)).pack(side="left")
        tk.Label(sor, text=ido_szoveg, fg="blue", font=("Arial", 10, "bold")).pack(side="left")

def auto_indit(masodperc):
    entry.delete(0, tk.END)
    entry.insert(0, str(masodperc))
    start_timer()

root = tk.Tk()
root.title("Egyszerű időzítő")
root.geometry("400x500")

instruction = tk.Label(root, text="Add meg az időt másodpercben:", font=("Arial", 14, "bold"))
instruction.pack(pady=10)

entry = tk.Entry(root)
entry.pack(pady=10)

button = tk.Button(root, text="Indít", command=start_timer)
button.pack(pady=10)

auto_label = tk.Label(root, text="Auto Set:", font=("Arial", 10, "bold"))
auto_label.pack(pady=(20, 5))

auto_frame = tk.Frame(root)
auto_frame.pack(pady=5)

tk.Button(auto_frame, text="10 mp", command=lambda: auto_indit(10), bg="#cce5ff", font=("Arial", 10)).pack(side="left", padx=5)
tk.Button(auto_frame, text="30 mp", command=lambda: auto_indit(30), bg="#cce5ff", font=("Arial", 10)).pack(side="left", padx=5)
tk.Button(auto_frame, text="1 perc", command=lambda: auto_indit(60), bg="#cce5ff", font=("Arial", 10)).pack(side="left", padx=5)

label = tk.Label(root, text="")
label.pack()

inditas_label = tk.Label(root, text="")
inditas_label.pack()

memoria_frame = tk.Frame(root)
memoria_frame.pack(pady=10)

memoria_lista = []
timer = BAIdozito(label, root)

root.mainloop()
