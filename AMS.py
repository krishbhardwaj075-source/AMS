import tkinter as tk
from tkinter import messagebox
import csv
import os
def mark_attendance():
    name = name_entry.get()
    roll = roll_entry.get()
    status = status_var.get()
    if name == "" or roll == "":
        messagebox.showerror("Error", "Please enter all fields!")
        return
    file_exists = os.path.isfile("attendance.csv")
    with open("attendance.csv", "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Roll No", "Status"])
        writer.writerow([name, roll, status])
    messagebox.shorootfo("Success", f"Attendance marked for {name}")
    name_entry.delete(0, tk.END)
    roll_entry.delete(0, tk.END)
    status_var.set("Present")
root = tk.Tk()
root.title("Attendance Management System")
root.geometry("300x250")
tk.Label(root, text="Name:").pack(pady=5)
name_entry = tk.Entry(root)
name_entry.pack()
tk.Label(root, text="Roll No:").pack(pady=5)
roll_entry = tk.Entry(root)
roll_entry.pack()
tk.Label(root, text="Status:").pack(pady=5)
status_var = tk.StringVar(value="Present")
tk.Radiobutton(root, text="Present", variable=status_var, value="Present").pack()
tk.Radiobutton(root, text="Absent", variable=status_var, value="Absent").pack()
tk.Button(root, text="Mark Attendance", command=mark_attendance).pack(pady=10)
root.mainloop()