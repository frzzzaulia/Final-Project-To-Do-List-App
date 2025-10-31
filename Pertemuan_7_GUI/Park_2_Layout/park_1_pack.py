import tkinter as tk
from tkinter import ttk

windows = tk.Tk()
windows.title("Contoh dari Button") # baru bikin jendela

ttk.Label(windows,text="Label 1").pack()
ttk.Button(windows, text="Button 2").pack
ttk.Label(windows,text="Label ketiga").pack(padx=50,pady=50)

windows.mainloop() # jalankan code