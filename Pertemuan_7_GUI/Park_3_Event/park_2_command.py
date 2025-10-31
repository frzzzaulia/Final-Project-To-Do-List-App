import tkinter as tk
from tkinter import ttk


def getSapa():
    print(f"Hello World!!!")
windows = tk.Tk()
windows.title("Using Command") # baru bikin jendela


btn = ttk.Button(windows,text="Sapa !",command=getSapa)
btn.pack(padx=10,pady=10)
windows.mainloop() # jalankan code