import tkinter as tk
from tkinter import ttk

def sambutan():
    print("Tombol berhasil diklik! Sebuah aksi akan muncul")

windows = tk.Tk()
windows.title("Contoh dari Button") # baru bikin jendela

tombol_aksi = ttk.Button(
    windows,
    text = "Create new schedule",
    command = sambutan
)

tombol_aksi.pack(padx=20,pady=20)
windows.mainloop() # jalankan code