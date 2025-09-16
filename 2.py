import tkinter as tk
import random

class NumberGuessingGame:
    def __init__(self, root):  # fixed __init__
        self.root = root
        self.root.title("Number Guessing Game")
        self.root.geometry("350x300")

        # Generate random number
        self.secret_number = random.randint(1, 100)
        self.attempts = 0

        # Title
        self.label_title = tk.Label(root, text="Guess the Number (1-100)", font=("Arial", 14))
        self.label_title.pack(pady=10)

        # Entry field
        self.entry = tk.Entry(root, font=("Arial", 12))
        self.entry.pack(pady=10)

        # Submit button
        self.btn = tk.Button(root, text="Submit Guess", command=self.check_guess, font=("Arial", 12))
        self.btn.pack(pady=10)

        # Result label
        self.result = tk.Label(root, text="", font=("Arial", 12))
        self.result.pack(pady=10)

        # Restart button
        self.restart_btn = tk.Button(root, text="Restart Game", command=self.restart_game, font=("Arial", 12))
        self.restart_btn.pack(pady=10)

    def check_guess(self):
        try:
            guess = int(self.entry.get())
            self.attempts += 1

            if guess < self.secret_number:
                self.result.config(text="Too low! Try again.")
            elif guess > self.secret_number:
                self.result.config(text="Too high! Try again.")
            else:
                self.result.config(text=f"🎉 Correct! You guessed it in {self.attempts} attempts.")
        except ValueError:
            self.result.config(text="⚠ Please enter a valid number.")

    def restart_game(self):
        self.secret_number = random.randint(1, 100)
        self.attempts = 0
        self.entry.delete(0, tk.END)
        self.result.config(text="Game restarted! Guess again.")

# Run the game
if __name__ == "__main__":  # fixed __main__
    root = tk.Tk()
    game = NumberGuessingGame(root)
    root.mainloop()
