import tkinter as tk
import random

choices = ["Rock", "Paper", "Scissors"]

def play(user_choice):
    comp_choice = random.choice(choices)
    if user_choice == comp_choice:
        result.set("It's a Tie!")
    elif (user_choice == "Rock" and comp_choice == "Scissors") or \
         (user_choice == "Paper" and comp_choice == "Rock") or \
         (user_choice == "Scissors" and comp_choice == "Paper"):
        result.set(f"You Win! Computer chose {comp_choice}")
    else:
        result.set(f"You Lose! Computer chose {comp_choice}")

root = tk.Tk()
root.title("Rock Paper Scissors Game")

result = tk.StringVar()

tk.Label(root, text="Choose Rock, Paper, or Scissors:").pack()

tk.Button(root, text="Rock", command=lambda: play("Rock")).pack()
tk.Button(root, text="Paper", command=lambda: play("Paper")).pack()
tk.Button(root, text="Scissors", command=lambda: play("Scissors")).pack()

tk.Label(root, textvariable=result, font=("Arial", 14)).pack()

root.mainloop()
