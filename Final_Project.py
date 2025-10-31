import tkinter as tk
from tkinter import ttk, messagebox

layarapp = tk.Tk()
layarapp.title("List It")
layarapp.geometry("600x400")
layarapp.config(bg="#5d9d9d")

class ListItApp():
    def __init__(self,listit):
        self.listit = listit
        
        self.tasks = []

        self.task_label = tk.Label(layarapp,text="Input task here",font=("Times New Roman",13),background="#5d9d9d")
        self.task_label.grid(row=0, column=0, sticky="w", padx=3, pady=3)
        self.date_label = tk.Label(layarapp,text="Input date here",font=("Times New Roman",13),background="#5d9d9d")
        self.date_label.grid(row=1, column=0, sticky="w", padx=3, pady=3)

        self.task_entry = tk.Entry(layarapp,width=30,font=("Times New Roman", 13))
        self.task_entry.grid(row=0, column=1, sticky="w", padx=3, pady=3)
        self.date_entry = tk.Entry(layarapp,width=30,font=("Times New Roman", 13))
        self.date_entry.grid(row=1, column=1, sticky="w", padx=3, pady=3)



def runApp():
    for widget in layarapp.winfo_children():
        widget.destroy()

    ListItApp(layarapp)

ttk.Label(layarapp,text="Welcome to List It",font=("Times New Roman",30),background="#5d9d9d").place(x=135,y=40)
ttk.Label(layarapp,text="Do you want to start listing your tasks?",font=("Times New Roman",20),background="#5d9d9d").place(x=85,y=120)
btn_start = tk.Button(layarapp,text="Start List",font=("Avenir Next LT Pro",10),width=20,bg= "#886285",fg="#f0f0f0",command=runApp)
btn_quit = tk.Button(layarapp,text="Quit App",font=("Avenir Next LT Pro",10),width=20,bg= "#886285",fg="#f0f0f0",command=layarapp.destroy)
btn_start.place(x=50,y=250)
btn_quit.place(x=380,y=250)
layarapp.mainloop()