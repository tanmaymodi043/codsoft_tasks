import tkinter as tk
from math import sqrt

# ---------------- Window ---------------- #
root = tk.Tk()
root.title("Neon Calculator")
root.geometry("420x700")
root.configure(bg="#0f172a")
root.resizable(False, False)

expression = ""

# ---------------- Display ---------------- #
display = tk.Label(
    root,
    text="0",
    anchor="e",
    padx=20,
    font=("Consolas", 32, "bold"),
    bg="#111827",
    fg="#00F5FF",
    height=2
)
display.pack(fill="x", padx=20, pady=(20, 10))


# ---------------- Functions ---------------- #
def update():
    display.config(text=expression if expression else "0")


def press(value):
    global expression
    expression += str(value)
    update()


def clear():
    global expression
    expression = ""
    update()


def backspace():
    global expression
    expression = expression[:-1]
    update()


def calculate():
    global expression
    try:
        result = str(eval(expression))
        expression = result
    except:
        expression = "Error"
    update()


def square():
    global expression
    try:
        expression = str(eval(expression) ** 2)
    except:
        expression = "Error"
    update()


def root_func():
    global expression
    try:
        expression = str(sqrt(eval(expression)))
    except:
        expression = "Error"
    update()


# ---------------- Hover Effect ---------------- #
def hover(widget, c):
    widget.bind("<Enter>", lambda e: widget.config(bg=c))
    widget.bind("<Leave>", lambda e: widget.config(bg="#1E293B"))


# ---------------- Button Creator ---------------- #
frame = tk.Frame(root, bg="#0f172a")
frame.pack(expand=True, fill="both", padx=15, pady=10)


def make_btn(text, row, col, cmd, color="#1E293B", fg="white"):
    btn = tk.Button(
        frame,
        text=text,
        command=cmd,
        font=("Segoe UI", 18, "bold"),
        bg=color,
        fg=fg,
        bd=0,
        relief="flat",
        activebackground="#334155",
        activeforeground="white",
        cursor="hand2"
    )
    btn.grid(row=row, column=col, sticky="nsew", padx=8, pady=8)
    hover(btn, "#334155")
    return btn


buttons = [
    ("C", clear, "#ef4444"),
    ("⌫", backspace, "#475569"),
    ("√", root_func, "#7c3aed"),
    ("/", lambda: press("/"), "#0ea5e9"),

    ("7", lambda: press("7"), "#1E293B"),
    ("8", lambda: press("8"), "#1E293B"),
    ("9", lambda: press("9"), "#1E293B"),
    ("*", lambda: press("*"), "#0ea5e9"),

    ("4", lambda: press("4"), "#1E293B"),
    ("5", lambda: press("5"), "#1E293B"),
    ("6", lambda: press("6"), "#1E293B"),
    ("-", lambda: press("-"), "#0ea5e9"),

    ("1", lambda: press("1"), "#1E293B"),
    ("2", lambda: press("2"), "#1E293B"),
    ("3", lambda: press("3"), "#1E293B"),
    ("+", lambda: press("+"), "#0ea5e9"),

    ("x²", square, "#7c3aed"),
    ("0", lambda: press("0"), "#1E293B"),
    (".", lambda: press("."), "#1E293B"),
    ("=", calculate, "#10b981"),
]

r = c = 0
for text, cmd, color in buttons:
    make_btn(text, r, c, cmd, color)
    c += 1
    if c == 4:
        c = 0
        r += 1

for i in range(5):
    frame.rowconfigure(i, weight=1)

for i in range(4):
    frame.columnconfigure(i, weight=1)


# ---------------- Footer ---------------- #
footer = tk.Label(
    root,
    text="NEON CALCULATOR",
    font=("Segoe UI", 10),
    fg="#38bdf8",
    bg="#0f172a"
)
footer.pack(pady=10)

# ---------------- Keyboard Support ---------------- #
root.bind("<Return>", lambda e: calculate())
root.bind("<BackSpace>", lambda e: backspace())
root.bind("<Escape>", lambda e: clear())

for ch in "0123456789+-*/.":
    root.bind(ch, lambda e, x=ch: press(x))

root.mainloop()