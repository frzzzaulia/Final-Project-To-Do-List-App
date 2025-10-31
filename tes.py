import tkinter as tk
from tkinter import ttk, messagebox

# Jendela Utama (Root Window)
layarapp = tk.Tk()
layarapp.title("List It")
layarapp.geometry("500x400") # Ubah ukuran awal agar sesuai dengan To-Do List
layarapp.config(bg="#f0f0f0") # Warna latar belakang netral

# Definisikan class To-Do List
class TodoListApp:
    def __init__(self, master):
        self.master = master
        self.master.title("To-Do List App")
        self.master.config(bg="#3498db")
        
        # Konfigurasi grid agar widget bisa memusat dan menyesuaikan ukuran
        self.master.grid_columnconfigure(0, weight=1)
        self.master.grid_columnconfigure(1, weight=1)
        self.master.grid_rowconfigure(1, weight=1) # Memberi bobot ke baris Listbox
        
        self.tasks = []

        # Membuat dan menempatkan widget
        self.task_entry = tk.Entry(master, width=30, font=('Arial', 14))
        self.task_entry.grid(row=0, column=0, padx=10, pady=10, sticky="ew") 

        add_button = tk.Button(master, text="Add Task", command=self.add_task, font=('Arial', 12), bg="#2ecc71", fg="#ecf0f1")
        add_button.grid(row=0, column=1, padx=10, pady=10, sticky="ew")

        self.task_listbox = tk.Listbox(master, width=40, height=10, font=('Arial', 12), bg="#ecf0f1", fg="#2c3e50", selectbackground="#3498db")
        self.task_listbox.grid(row=1, column=0, columnspan=2, padx=10, pady=10, sticky="nsew")

        remove_button = tk.Button(master, text="Remove Task", command=self.remove_task, font=('Arial', 12), bg="#e74c3c", fg="#ecf0f1")
        remove_button.grid(row=2, column=0, padx=10, pady=10, sticky="ew")

        complete_button = tk.Button(master, text="Complete Task", command=self.complete_task, font=('Arial', 12), bg="#f39c12", fg="#ecf0f1")
        complete_button.grid(row=2, column=1, padx=10, pady=10, sticky="ew")

        self.task_listbox.bind('<Double-Button-1>', lambda event: self.complete_task())
        
    def add_task(self):
        task = self.task_entry.get()
        if task and task.strip():
            self.tasks.append(task.strip())
            self.update_task_list()
            self.task_entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter a task.")

    def remove_task(self):
        selected_task_index = self.task_listbox.curselection()
        if selected_task_index:
            self.tasks.pop(selected_task_index[0])
            self.update_task_list()

    def complete_task(self):
        selected_task_index = self.task_listbox.curselection()
        if selected_task_index:
            index = selected_task_index[0]
            task_to_complete = self.tasks[index]
            
            if not task_to_complete.startswith("[Done] "):
                self.tasks[index] = f"[Done] {task_to_complete}"
                self.update_task_list()

    def update_task_list(self):
        self.task_listbox.delete(0, tk.END)
        for task in self.tasks:
            self.task_listbox.insert(tk.END, task)

# Fungsi untuk transisi dari Welcome Screen ke To-Do List App
def runApp():
    # 1. Hapus semua widget di layarapp (Welcome Screen)
    for widget in layarapp.winfo_children():
        widget.destroy()
        
    # 2. Inisialisasi dan tampilkan To-Do List App di jendela yang sama
    TodoListApp(layarapp)

# --- Welcome Screen Setup ---
layarapp.title("List It")
layarapp.geometry("750x475")
layarapp.config(bg="#f0f0f0") 
layarapp.grid_columnconfigure(0, weight=1) # Memastikan widget welcome screen terpusat

# Widget Welcome Screen
ttk.Label(layarapp, text="Welcome to List It", font=("Bahnscrift", 30), background="#f0f0f0").grid(row=0, column=0, sticky="n", padx=5, pady=5)
ttk.Label(layarapp, text="Do you want to start listing your tasks?", font=("Bahnscrift", 15), background="#f0f0f0").grid(row=1, column=0, sticky="n", padx=5, pady=5)
btn_start = ttk.Button(layarapp, text="Start List", command=runApp)
btn_start.grid(row=2, column=0, sticky="n", padx=5, pady=5)

layarapp.mainloop()