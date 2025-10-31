import tkinter as tk
from tkinter import ttk

windows = tk.Tk()
windows.title("Summer Love") # baru bikin jendela

label_sambutan = ttk.Label(
    windows,
    text = "Annyeong Haseyo",
    font = ("Calibri",10)
)

label_sambutan.pack(pady=20,padx=20) # style atau layout
windows.mainloop() # jalankan code