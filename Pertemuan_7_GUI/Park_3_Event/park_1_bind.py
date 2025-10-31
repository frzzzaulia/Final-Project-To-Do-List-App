import tkinter as tk
from tkinter import ttk


def getSapa(event):
    print(f"Hello World!!!")
windows = tk.Tk()
windows.title("Using Command") # baru bikin jendela

label = ttk.Label(windows,text="Arahkan mouse ke sini")
label.bind("<Enter>",getSapa)
label.pack(padx=10,pady=10)
windows.mainloop() # jalankan code