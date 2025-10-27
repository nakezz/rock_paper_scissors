import tkinter as tk
import random

# --- Game logic ---
def play(player_choice):
    global player_score, computer_score, tie_count, total_rounds
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)
    total_rounds += 1

    result_text = f"You chose {player_choice}\nComputer chose {computer_choice}\n"

    if player_choice == computer_choice:
        result_text += "It's a tie!"
        tie_count += 1
    elif (player_choice == "rock" and computer_choice == "scissors") or \
         (player_choice == "paper" and computer_choice == "rock") or \
         (player_choice == "scissors" and computer_choice == "paper"):
        result_text += "You win this round!"
        player_score += 1
    else:
        result_text += "Computer wins this round!"
        computer_score += 1

    result_label.config(text=result_text)
    update_scoreboard()

# --- Update scoreboard labels ---
def update_scoreboard():
    score_label.config(text=f"Total Rounds: {total_rounds}")
    player_label.config(text=f"Player Wins 🧍‍♂️: {player_score}")
    computer_label.config(text=f"Computer Wins 💻: {computer_score}")
    tie_label.config(text=f"Ties 🤝: {tie_count}")

# --- Reset the game ---
def reset_game():
    global player_score, computer_score, tie_count, total_rounds
    player_score = 0
    computer_score = 0
    tie_count = 0
    total_rounds = 0
    result_label.config(text="Let's play Rock, Paper, Scissors!")
    update_scoreboard()

# --- Main Window ---
window = tk.Tk()
window.title("Rock Paper Scissors")
window.geometry("420x500")
window.config(bg="#f0f0f0")

# --- Variables ---
player_score = 0
computer_score = 0
tie_count = 0
total_rounds = 0

# --- Labels ---
title_label = tk.Label(window, text="🎮 Rock Paper Scissors 🎮", font=("Arial", 20, "bold"), bg="#f0f0f0")
title_label.pack(pady=20)

result_label = tk.Label(window, text="Let's play Rock, Paper, Scissors!", font=("Arial", 12), bg="#f0f0f0", justify="center")
result_label.pack(pady=10)

# --- Buttons ---
button_frame = tk.Frame(window, bg="#f0f0f0")
button_frame.pack(pady=20)

rock_button = tk.Button(button_frame, text="🪨 Rock", font=("Arial", 12), width=10, command=lambda: play("rock"))
rock_button.grid(row=0, column=0, padx=5)

paper_button = tk.Button(button_frame, text="📄 Paper", font=("Arial", 12), width=10, command=lambda: play("paper"))
paper_button.grid(row=0, column=1, padx=5)

scissors_button = tk.Button(button_frame, text="✂️ Scissors", font=("Arial", 12), width=10, command=lambda: play("scissors"))
scissors_button.grid(row=0, column=2, padx=5)

# --- Scoreboard Frame ---
scoreboard_frame = tk.LabelFrame(window, text="📊 Scoreboard", font=("Arial", 14, "bold"), bg="#f0f0f0", padx=10, pady=10)
scoreboard_frame.pack(pady=20)

score_label = tk.Label(scoreboard_frame, text="Total Rounds: 0", font=("Arial", 12), bg="#f0f0f0")
score_label.grid(row=0, column=0, columnspan=2, pady=5)

player_label = tk.Label(scoreboard_frame, text="Player Wins 🧍‍♂️: 0", font=("Arial", 12), bg="#f0f0f0")
player_label.grid(row=1, column=0, sticky="w", pady=5)

computer_label = tk.Label(scoreboard_frame, text="Computer Wins 💻: 0", font=("Arial", 12), bg="#f0f0f0")
computer_label.grid(row=2, column=0, sticky="w", pady=5)

tie_label = tk.Label(scoreboard_frame, text="Ties 🤝: 0", font=("Arial", 12), bg="#f0f0f0")
tie_label.grid(row=3, column=0, sticky="w", pady=5)

# --- Reset Button ---
reset_button = tk.Button(window, text="🔄 Reset Game", font=("Arial", 12, "bold"), bg="#d9d9d9", command=reset_game)
reset_button.pack(pady=20)

# --- Run the GUI ---
window.mainloop()
