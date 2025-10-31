import tkinter as tk
from tkinter import ttk

windows = tk.Tk()
windows.title("Contoh dari Button") # baru bikin jendela

# email
ttk.Label(windows,text="Email: ").grid(row=0,column=0,sticky="w",padx=5,pady=5)
ttk.Entry(windows,).grid(row=0,column=1,padx=5,pady=5)
# password
ttk.Label(windows,text="Password: ").grid(row=1,column=0,sticky="w",padx=5,pady=5)
ttk.Entry(windows,).grid(row=1,column=1,padx=5,pady=5)
windows.mainloop() # jalankan code