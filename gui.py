import tkinter as tk
from tkinter import messagebox
from game import TicTacToe
from ai_agent import AiAgent
import time

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe AI")
        self.game = TicTacToe()
        self.ai = AiAgent('O')
        self.human_player = 'X'
        self.buttons = []
        self.create_board()

    def create_board(self):
        for i in range(9):
            btn = tk.Button(self.root, text=' ', font=('Arial', 20), height=3, width=6,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)
        
        self.status_label = tk.Label(self.root, text="Your Turn (X)", font=('Arial', 12))
        self.status_label.grid(row=3, column=0, columnspan=3)
        
        reset_btn = tk.Button(self.root, text="Reset", command=self.reset_game)
        reset_btn.grid(row=4, column=0, columnspan=3)

    def on_click(self, index):
        # Human Move
        if self.game.board[index] == ' ' and self.game.current_winner is None:
            self.game.make_move(index, self.human_player)
            self.buttons[index].config(text=self.human_player)
            
            if self.check_game_over(self.human_player):
                return

            self.status_label.config(text="AI Thinking...")
            self.root.update()
            
            # AI Move
            # Small delay to make it feel natural
            self.root.after(500, self.ai_move)

    def ai_move(self):
        if self.game.current_winner is None and self.game.empty_squares():
            move = self.ai.get_best_move(self.game)
            self.game.make_move(move, self.ai.letter)
            self.buttons[move].config(text=self.ai.letter)
            
            if self.check_game_over(self.ai.letter):
                return
            
            self.status_label.config(text="Your Turn (X)")

    def check_game_over(self, player):
        if self.game.current_winner:
            self.status_label.config(text=f"{player} Wins!")
            messagebox.showinfo("Game Over", f"{player} Wins!")
            self.disable_buttons()
            return True
        elif not self.game.empty_squares():
            self.status_label.config(text="It's a Tie!")
            messagebox.showinfo("Game Over", "It's a Tie!")
            return True
        return False

    def disable_buttons(self):
        for btn in self.buttons:
            btn.config(state=tk.DISABLED)

    def reset_game(self):
        self.game = TicTacToe()
        for btn in self.buttons:
            btn.config(text=' ', state=tk.NORMAL)
        self.status_label.config(text="Your Turn (X)")

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
