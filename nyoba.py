import json
import os

# --- Konfigurasi File ---
FILE_JADWAL = "data_jadwal.json" 

# --- FUNGSI I/O DATA ---
def load_jadwal():
    """Memuat data dari file JSON."""
    if os.path.exists(FILE_JADWAL):
        try:
            with open(FILE_JADWAL, 'r') as f:
                # Menggunakan json.load untuk membaca data dari file
                return json.load(f)
        except json.JSONDecodeError:
            # Jika file kosong atau rusak, kembalikan list kosong
            return [] 
    return [] # Jika file belum ada, kembalikan list kosong

def save_jadwal(data):
    """Menyimpan data ke file JSON."""
    with open(FILE_JADWAL, 'w') as f:
        # Menggunakan json.dump untuk menulis data ke file
        json.dump(data, f, indent=4) 
    print("✨ Data jadwal telah disimpan ke file.")
    
# --- FUNGSI TAMPILKAN JADWAL ---
def tampilkan_jadwal(jadwal):
    """Mencetak semua jadwal yang tersimpan."""
    if not jadwal:
        print("\n😔 Belum ada jadwal yang tersimpan.")
        return
    
    print("\n📝 Daftar Jadwal Anda Saat Ini:")
    for i, acara in enumerate(jadwal):
        print(f"{i+1}. **{acara['nama']}** pada pukul **{acara['waktu']}**")
    print("---------------------------------")
# ---------------------------------------------


# --- PROGRAM UTAMA ---
# 1. Muat data saat program dimulai
jadwal_list = load_jadwal() 

print("Welcome to Dummy Project")

# 2. Menggunakan Loop agar program berjalan terus menerus
while True:
    print("\n=====Menu=====")
    print("1. Start Project")
    print("2. Exit")
    selection = input("Select => ")

    match selection:
        case "1":
            print("\n=====Project Menu=====")
            print("1. Tulis jadwal baru")
            print("2. Remind jadwal yang sudah ada")
            print("3. Ubah jadwal (Belum diimplementasikan)")
            sub_selection = input("Select Action => ")
            
            match sub_selection:
                case "1":
                    # LOGIKA: Tulis jadwal baru
                    print("\n--- Input Jadwal Baru ---")
                    nama_acara = input("Masukkan Nama Acara: ")
                    waktu_acara = input("Masukkan Waktu (cth: 14:00): ")
                    
                    acara_baru = {
                        "nama": nama_acara,
                        "waktu": waktu_acara
                    }
                    
                    jadwal_list.append(acara_baru)
                    
                    # PASTIKAN save_jadwal DIPANGGIL SETELAH PENAMBAHAN DATA
                    save_jadwal(jadwal_list) 
                    
                    print(f"\n✅ Jadwal **{nama_acara}** berhasil ditambahkan!")

                case "2":
                    # LOGIKA: Remind jadwal yang sudah ada
                    tampilkan_jadwal(jadwal_list)

                case "3":
                    print("Anda memilih: Ubah jadwal (Belum diimplementasikan)")
                case _:
                    print("Input tidak valid! Silakan pilih 1, 2, atau 3!")

        case "2":
            # LOGIKA: Keluar dari program
            print("Exit Game. Sampai jumpa!")
            break # Hentikan loop while

        case _:
            print("Input tidak valid! Silakan pilih 1 atau 2!")
