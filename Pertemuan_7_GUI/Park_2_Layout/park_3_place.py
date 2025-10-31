import tkinter as tk
from tkinter import ttk
from datetime import datetime

# 1. Definisi fungsi untuk memperbarui waktu
def update_date():
    # Mengambil tanggal dan waktu saat ini
    current_date_time = datetime.now()
    
    # Format tanggal sesuai keinginan Anda (misalnya: "Jumat, 31 Oktober 2025")
    # %A: Nama hari penuh, %d: Tanggal, %B: Nama bulan penuh, %Y: Tahun
    date_string = current_date_time.strftime("%A, %d %B %Y")
    
    # Mengatur nilai StringVar, yang otomatis memperbarui ttk.Label
    date_var.set(date_string)
    
    # 2. Panggil fungsi ini lagi setelah 60000 milidetik (1 menit)
    # Ini menjadwalkan update berikutnya. 
    # Untuk tanggal, 1 menit cukup. Untuk jam/detik, gunakan 1000 ms.
    root.after(60000, update_date) 

# --- Persiapan Tkinter ---
root = tk.Tk()
root.title("Tanggal Hari Ini")

# 3. Membuat StringVar untuk menampung teks yang berubah
date_var = tk.StringVar() 
date_var.set("Memuat Tanggal...") # Nilai awal

# 4. Membuat Label dan mengaitkannya dengan StringVar
date_label = ttk.Label(root, textvariable=date_var, font=('Helvetica', 16, 'bold'))
date_label.pack(padx=20, pady=20)

# 5. Memulai proses pembaruan pertama kali
update_date()

# Memulai loop utama aplikasi
root.mainloop()