import tkinter as tk
from tkinter import ttk, messagebox

# ---------------- Window ---------------- #
root = tk.Tk()
root.title("Contact Book")
root.geometry("900x550")
root.configure(bg="#0f172a")
root.resizable(False, False)

contacts = []

# ---------------- Functions ---------------- #
def refresh():
    table.delete(*table.get_children())
    for i, c in enumerate(contacts):
        table.insert("", "end", iid=i, values=(c["name"], c["phone"], c["email"]))

def add_contact():
    if name_var.get() == "" or phone_var.get() == "":
        messagebox.showwarning("Missing Data", "Name and Phone are required!")
        return

    contacts.append({
        "name": name_var.get(),
        "phone": phone_var.get(),
        "email": email_var.get()
    })

    clear_fields()
    refresh()

def delete_contact():
    try:
        item = table.selection()[0]
        contacts.pop(int(item))
        refresh()
    except:
        messagebox.showwarning("Warning", "Select a contact!")

def update_contact():
    try:
        item = table.selection()[0]

        contacts[int(item)] = {
            "name": name_var.get(),
            "phone": phone_var.get(),
            "email": email_var.get()
        }

        clear_fields()
        refresh()

    except:
        messagebox.showwarning("Warning", "Select a contact!")

def select_contact(event):
    try:
        item = table.selection()[0]
        c = contacts[int(item)]

        name_var.set(c["name"])
        phone_var.set(c["phone"])
        email_var.set(c["email"])
    except:
        pass

def search():
    keyword = search_var.get().lower()

    table.delete(*table.get_children())

    for i, c in enumerate(contacts):
        if keyword in c["name"].lower() or keyword in c["phone"]:
            table.insert("", "end", iid=i,
                         values=(c["name"], c["phone"], c["email"]))

def clear_fields():
    name_var.set("")
    phone_var.set("")
    email_var.set("")

# ---------------- Variables ---------------- #
name_var = tk.StringVar()
phone_var = tk.StringVar()
email_var = tk.StringVar()
search_var = tk.StringVar()

# ---------------- Title ---------------- #
title = tk.Label(
    root,
    text="CONTACT BOOK",
    bg="#0f172a",
    fg="#38bdf8",
    font=("Segoe UI", 24, "bold")
)
title.pack(pady=15)

# ---------------- Left Panel ---------------- #
left = tk.Frame(root, bg="#1e293b", padx=20, pady=20)
left.place(x=20, y=70, width=280, height=450)

tk.Label(left, text="Name", bg="#1e293b", fg="white").pack(anchor="w")
tk.Entry(left, textvariable=name_var, font=("Segoe UI", 11)).pack(fill="x", pady=5)

tk.Label(left, text="Phone", bg="#1e293b", fg="white").pack(anchor="w", pady=(10,0))
tk.Entry(left, textvariable=phone_var, font=("Segoe UI", 11)).pack(fill="x", pady=5)

tk.Label(left, text="Email", bg="#1e293b", fg="white").pack(anchor="w", pady=(10,0))
tk.Entry(left, textvariable=email_var, font=("Segoe UI", 11)).pack(fill="x", pady=5)

tk.Button(
    left,
    text="➕ Add Contact",
    bg="#10b981",
    fg="white",
    font=("Segoe UI",11,"bold"),
    command=add_contact
).pack(fill="x", pady=10)

tk.Button(
    left,
    text="✏ Update",
    bg="#3b82f6",
    fg="white",
    font=("Segoe UI",11,"bold"),
    command=update_contact
).pack(fill="x", pady=5)

tk.Button(
    left,
    text="🗑 Delete",
    bg="#ef4444",
    fg="white",
    font=("Segoe UI",11,"bold"),
    command=delete_contact
).pack(fill="x", pady=5)

# ---------------- Right Panel ---------------- #
right = tk.Frame(root, bg="#0f172a")
right.place(x=320, y=70, width=560, height=450)

search_box = tk.Entry(
    right,
    textvariable=search_var,
    font=("Segoe UI",12)
)
search_box.pack(fill="x", pady=10)

tk.Button(
    right,
    text="🔍 Search",
    bg="#8b5cf6",
    fg="white",
    command=search
).pack(pady=5)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    background="#1e293b",
    foreground="white",
    fieldbackground="#1e293b",
    rowheight=28,
    font=("Segoe UI",10)
)

style.configure(
    "Treeview.Heading",
    background="#38bdf8",
    foreground="black",
    font=("Segoe UI",11,"bold")
)

table = ttk.Treeview(
    right,
    columns=("Name","Phone","Email"),
    show="headings",
    height=13
)

table.heading("Name", text="Name")
table.heading("Phone", text="Phone")
table.heading("Email", text="Email")

table.column("Name", width=170)
table.column("Phone", width=140)
table.column("Email", width=220)

table.pack(fill="both", expand=True, pady=10)

table.bind("<<TreeviewSelect>>", select_contact)

root.mainloop()