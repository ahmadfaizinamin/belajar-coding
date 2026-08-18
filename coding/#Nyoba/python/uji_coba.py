import tkinter as tk
from tkinter import messagebox
root = tk.Tk()
root.title("a")
root.geometry("400x400")

def klik():
    messagebox.showinfo("Halo", "Halo Bang")

tombol = tk.Button(root, text="klik", width=15, bg="red", command=klik)
tombol.pack(pady=50)

root.mainloop()