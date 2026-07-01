import tkinter as tk
from tkinter import ttk
import random
import string

# ---------------- Password Generator ---------------- #

def generate_password():
    chars = ""
    if upper_var.get():
        chars += string.ascii_uppercase
    if lower_var.get():
        chars += string.ascii_lowercase
    if number_var.get():
        chars += string.digits
    if symbol_var.get():
        chars += "!@#$%^&*()_-+=<>?/"

    if chars == "":
        password_var.set("Select at least one option")
        return

    password = "".join(random.choice(chars) for _ in range(length_var.get()))
    password_var.set(password)

    # Random Accent Color
    color = random.choice([
        "#00E5FF", "#00FF95", "#FF4D6D",
        "#FFD166", "#8B5CF6", "#FF7B00"
    ])
    password_entry.config(fg=color)

def copy_password():
    root.clipboard_clear()
    root.clipboard_append(password_var.get())
    status.config(text="✔ Password Copied!", fg="#00ff99")

# ---------------- Window ---------------- #

root = tk.Tk()
root.title("Cyber Password Generator")
root.geometry("500x600")
root.configure(bg="#10131a")
root.resizable(False, False)

password_var = tk.StringVar()
length_var = tk.IntVar(value=12)

upper_var = tk.BooleanVar(value=True)
lower_var = tk.BooleanVar(value=True)
number_var = tk.BooleanVar(value=True)
symbol_var = tk.BooleanVar(value=True)

# ---------------- Title ---------------- #

title = tk.Label(
    root,
    text="PASSWORD GENERATOR",
    font=("Segoe UI", 22, "bold"),
    fg="#00E5FF",
    bg="#10131a"
)
title.pack(pady=20)

# ---------------- Password Box ---------------- #

password_entry = tk.Entry(
    root,
    textvariable=password_var,
    font=("Consolas", 18),
    justify="center",
    bg="#1C1F26",
    fg="#00E5FF",
    bd=0,
    width=28
)
password_entry.pack(ipady=12)

# ---------------- Length ---------------- #

tk.Label(
    root,
    text="Password Length",
    bg="#10131a",
    fg="white",
    font=("Segoe UI", 12)
).pack(pady=(25,5))

slider = ttk.Scale(
    root,
    from_=4,
    to=32,
    orient="horizontal",
    variable=length_var
)
slider.pack(fill="x", padx=40)

length_label = tk.Label(
    root,
    textvariable=length_var,
    bg="#10131a",
    fg="#FFD166",
    font=("Segoe UI", 14, "bold")
)
length_label.pack(pady=5)

# ---------------- Options ---------------- #

frame = tk.Frame(root, bg="#10131a")
frame.pack(pady=15)

style = {
    "bg":"#10131a",
    "fg":"white",
    "font":("Segoe UI",12),
    "selectcolor":"#222"
}

tk.Checkbutton(frame,text="Uppercase",variable=upper_var,**style).grid(row=0,column=0,sticky="w",padx=15,pady=5)
tk.Checkbutton(frame,text="Lowercase",variable=lower_var,**style).grid(row=1,column=0,sticky="w",padx=15,pady=5)
tk.Checkbutton(frame,text="Numbers",variable=number_var,**style).grid(row=2,column=0,sticky="w",padx=15,pady=5)
tk.Checkbutton(frame,text="Symbols",variable=symbol_var,**style).grid(row=3,column=0,sticky="w",padx=15,pady=5)

# ---------------- Buttons ---------------- #

generate_btn = tk.Button(
    root,
    text="Generate Password",
    command=generate_password,
    font=("Segoe UI",13,"bold"),
    bg="#00B894",
    fg="white",
    bd=0,
    width=22,
    height=2,
    cursor="hand2"
)
generate_btn.pack(pady=20)

copy_btn = tk.Button(
    root,
    text="Copy Password",
    command=copy_password,
    font=("Segoe UI",13,"bold"),
    bg="#3B82F6",
    fg="white",
    bd=0,
    width=22,
    height=2,
    cursor="hand2"
)
copy_btn.pack()

# ---------------- Status ---------------- #

status = tk.Label(
    root,
    text="",
    bg="#10131a",
    fg="#00ff99",
    font=("Segoe UI",11)
)
status.pack(pady=15)

# ---------------- Footer ---------------- #

footer = tk.Label(
    root,
    text="Python UI Project",
    bg="#10131a",
    fg="gray",
    font=("Segoe UI",10)
)
footer.pack(side="bottom", pady=10)

root.mainloop()