import tkinter as tk
from tkinter import messagebox


def greet_user():
    name = name_entry.get().strip()

    if not name:
        messagebox.showwarning("Input Required","Please enter your name.")
        return

    result_label.config(text=f"Hello, {name}!")


root = tk.Tk()
root.title("Greeting Application")
root.geometry("350x200")

title_label = tk.Label(
    root,
    text="Welcome to Python GUI",
    font=("Arial", 14)
)
title_label.pack(pady=10)

name_entry = tk.Entry(root, width=30)
name_entry.pack(pady=5)

greet_button = tk.Button(
    root,
    text="Greet",
    command=greet_user
)
greet_button.pack(pady=5)

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

root.mainloop()
