import tkinter as tk
from tkinter import ttk

def cetak_pesan():
    data_inputan = input_nama.get()
    print(f"Teks yang diinputkan {data_inputan}")

windows = tk.Tk()
windows.title("Contoh dari Button") # baru bikin jendela

input_nama = ttk.Entry(windows, width=30)
input_nama.pack(padx=20,pady=20)

tombol_cetak= ttk.Button(windows, text="Submit",command=cetak_pesan)
tombol_cetak.pack(padx=20,pady=20)
windows.mainloop() # jalankan code