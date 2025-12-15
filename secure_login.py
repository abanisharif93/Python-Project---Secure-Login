#This project creats gui to log in securely with 3 attempts max. 

import tkinter as tk
from tkinter import messagebox


def validate_password():
    attempts = 3
    entered_password = password_entry.get()

    if entered_password == "1234":
        "welcome to the project"
        messagebox.showinfo('Access granted', "Welcome to the project!")
        root.destroy()
        open_project()
    else:
        attempts -= 1
        if attempts > 0:
            messagebox.showwarning("Access denied", f"Incorrect password. you have {attempts} attempt(s) left.")
            password_entry.delete(0, tk.END)
        else:
            messagebox.showerror("Access denied", "You have exceed the maximum number of attempts.")
            root.destroy()


def open_project():
    project_window = tk.Tk()
    project_window.title("Project")
    tk.Label(project_window, text="project opened").pack(padx=20, pady=20)
    project_window.mainloop()


root = tk.Tk()
root.title("Secure Project Access")
title = tk.Label(root, text="secure project access")
title.pack(pady=20)
title.config(fg='white', bg="green", font=("Helvetica", 20, "bold"))
inst_label = tk.Label(root, text="you have three chances to enter the correct password \n"
                                 "Please provide the correct password to access the project.")
inst_label.pack(pady=10)
inst_label.config(fg="green", font={"Helvetica", 10, "Bold"})
tk.Label(root, text="enter password: ").pack(padx=10, pady=10)
password_entry = tk.Entry(root, show="*")
password_entry.pack(padx=10, pady=10)
submit_button = tk.Button(root, text="Submit", command=validate_password)
submit_button.pack(pady=10)
password_entry.focus_set()
root.mainloop()
