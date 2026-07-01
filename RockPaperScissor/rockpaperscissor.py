import tkinter as tk
import random

# -------------------- Window --------------------
root = tk.Tk()
root.title("Neon Rock Paper Scissors")
root.geometry("700x500")
root.configure(bg="#0f172a")
root.resizable(False, False)

choices = ["Rock", "Paper", "Scissors"]
colors = ["#0ea5e9", "#10b981", "#8b5cf6", "#ef4444", "#f59e0b"]

player_score = 0
computer_score = 0
difficulty = tk.StringVar(value="Easy")

# -------------------- Functions --------------------
def set_theme():
    root.configure(bg=random.choice(colors))
    title.config(bg=root["bg"])
    result.config(bg=root["bg"])
    score.config(bg=root["bg"])

def computer_move(player):
    if difficulty.get() == "Easy":
        return random.choice(choices)

    elif difficulty.get() == "Medium":
        if random.random() < 0.6:
            counter = {
                "Rock": "Paper",
                "Paper": "Scissors",
                "Scissors": "Rock"
            }
            return counter[player]
        return random.choice(choices)

    else:  # Hard
        counter = {
            "Rock": "Paper",
            "Paper": "Scissors",
            "Scissors": "Rock"
        }
        return counter[player]

def play(player):
    global player_score, computer_score

    set_theme()

    computer = computer_move(player)

    player_box.config(text=player)
    computer_box.config(text=computer)

    if player == computer:
        result.config(text="DRAW", fg="yellow")

    elif (player=="Rock" and computer=="Scissors") or \
         (player=="Paper" and computer=="Rock") or \
         (player=="Scissors" and computer=="Paper"):
        player_score += 1
        result.config(text="YOU WIN!", fg="#00ff99")

    else:
        computer_score += 1
        result.config(text="COMPUTER WINS!", fg="#ff5555")

    score.config(
        text=f"You : {player_score}    Computer : {computer_score}"
    )

def reset():
    global player_score, computer_score
    player_score = computer_score = 0
    score.config(text="You : 0    Computer : 0")
    result.config(text="Choose Your Move", fg="white")
    player_box.config(text="?")
    computer_box.config(text="?")

# -------------------- Title --------------------
title = tk.Label(
    root,
    text="ROCK • PAPER • SCISSORS",
    font=("Segoe UI",22,"bold"),
    bg=root["bg"],
    fg="cyan"
)
title.pack(pady=15)

# -------------------- Difficulty --------------------
frame_top = tk.Frame(root,bg=root["bg"])
frame_top.pack()

tk.Label(frame_top,text="Difficulty:",
         bg=root["bg"],fg="white",
         font=("Segoe UI",12,"bold")).pack(side="left")

tk.OptionMenu(frame_top,difficulty,"Easy","Medium","Hard").pack(side="left")

# -------------------- Arena --------------------
arena = tk.Frame(root,bg=root["bg"])
arena.pack(pady=25)

player_box = tk.Label(
    arena,text="?",
    width=12,height=5,
    bg="#1e293b",
    fg="white",
    font=("Segoe UI",18,"bold")
)
player_box.grid(row=0,column=0,padx=40)

tk.Label(
    arena,text="VS",
    bg=root["bg"],
    fg="orange",
    font=("Arial",24,"bold")
).grid(row=0,column=1)

computer_box = tk.Label(
    arena,text="?",
    width=12,height=5,
    bg="#1e293b",
    fg="white",
    font=("Segoe UI",18,"bold")
)
computer_box.grid(row=0,column=2,padx=40)

# -------------------- Result --------------------
result = tk.Label(
    root,
    text="Choose Your Move",
    bg=root["bg"],
    fg="white",
    font=("Segoe UI",18,"bold")
)
result.pack()

score = tk.Label(
    root,
    text="You : 0    Computer : 0",
    bg=root["bg"],
    fg="white",
    font=("Segoe UI",16)
)
score.pack(pady=10)

# -------------------- Buttons --------------------
buttons = tk.Frame(root,bg=root["bg"])
buttons.pack(pady=20)

style = {
    "font":("Segoe UI",14,"bold"),
    "width":10,
    "height":2,
    "fg":"white",
    "bd":0,
    "cursor":"hand2"
}

tk.Button(
    buttons,text="🪨 Rock",
    bg="#3b82f6",
    command=lambda:play("Rock"),
    **style
).grid(row=0,column=0,padx=10)

tk.Button(
    buttons,text="📄 Paper",
    bg="#10b981",
    command=lambda:play("Paper"),
    **style
).grid(row=0,column=1,padx=10)

tk.Button(
    buttons,text="✂ Scissors",
    bg="#f59e0b",
    command=lambda:play("Scissors"),
    **style
).grid(row=0,column=2,padx=10)

tk.Button(
    root,
    text="Reset",
    command=reset,
    bg="#ef4444",
    fg="white",
    font=("Segoe UI",14,"bold"),
    bd=0,
    padx=20,
    pady=8
).pack(pady=20)

root.mainloop()