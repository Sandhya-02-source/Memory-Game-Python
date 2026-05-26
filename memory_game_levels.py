import tkinter as tk
from tkinter import messagebox
import random

root = tk.Tk()
root.title("Memory Game - Levels")
root.geometry("600x700")
root.configure(bg="black")

title = tk.Label(
    root,
    text="Memory Matching Game",
    font=("Arial", 26, "bold"),
    bg="black",
    fg="cyan"
)
title.pack(pady=20)

level_label = tk.Label(
    root,
    text="Level 1",
    font=("Arial", 18, "bold"),
    bg="black",
    fg="yellow"
)
level_label.pack()

frame = tk.Frame(root, bg="black")
frame.pack(pady=20)

# Levels
levels = {
    1: ['🍎', '🍌', '🍇', '🍒'],
    2: ['🍎', '🍌', '🍇', '🍒', '🥝', '🍉'],
    3: ['🍎', '🍌', '🍇', '🍒', '🥝', '🍉', '🥭', '🍍']
}

current_level = 1
buttons = []
clicked = []
matched = []
symbols = []

def start_level(level):

    global symbols, buttons, clicked, matched

    for widget in frame.winfo_children():
        widget.destroy()

    clicked = []
    matched = []
    buttons = []

    symbols = levels[level] * 2
    random.shuffle(symbols)

    cols = 4

    for i in range(len(symbols)):

        btn = tk.Button(
            frame,
            text="",
            width=8,
            height=4,
            font=("Arial", 18, "bold"),
            bg="white",
            command=lambda i=i: button_click(i)
        )

        btn.grid(
            row=i // cols,
            column=i % cols,
            padx=10,
            pady=10
        )

        buttons.append(btn)

def button_click(index):

    if index in clicked or index in matched:
        return

    buttons[index]["text"] = symbols[index]
    buttons[index]["bg"] = "orange"

    clicked.append(index)

    if len(clicked) == 2:
        root.after(800, check_match)

def check_match():

    global current_level

    b1, b2 = clicked[0], clicked[1]

    if symbols[b1] == symbols[b2]:

        buttons[b1]["bg"] = "green"
        buttons[b2]["bg"] = "green"

        matched.extend([b1, b2])

        if len(matched) == len(symbols):

            if current_level < 3:

                messagebox.showinfo(
                    "Level Complete",
                    f"You completed Level {current_level}"
                )

                current_level += 1

                level_label.config(
                    text=f"Level {current_level}"
                )

                start_level(current_level)

            else:

                messagebox.showinfo(
                    "Congratulations",
                    "You completed all levels!"
                )

    else:

        buttons[b1]["text"] = ""
        buttons[b2]["text"] = ""

        buttons[b1]["bg"] = "white"
        buttons[b2]["bg"] = "white"

    clicked.clear()

# Start Game
start_level(current_level)

# Exit Button
exit_btn = tk.Button(
    root,
    text="Exit",
    font=("Arial", 14, "bold"),
    bg="red",
    fg="white",
    command=root.destroy
)

exit_btn.pack(pady=20)

root.mainloop()