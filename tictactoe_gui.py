# tictactoe_gui.py
# GUI interface for Tic-Tac-Toe using tkinter, reusing tictactoe_logic.py

import tkinter as tk
from tkinter import messagebox
from tictactoe_logic import TicTacToe

class TicTacToeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe vs AI (Gemini/Ollama)")
        self.game = TicTacToe()
        self.buttons = []
        self.status_label = tk.Label(root, text="Tu turno (X)", font=("Arial", 14))
        self.status_label.grid(row=0, column=0, columnspan=3, pady=5)
        self.create_board()
        self.update_board()

    def create_board(self):
        for i in range(9):
            btn = tk.Button(self.root, text="", width=6, height=3, font=("Arial", 24),
                            command=lambda idx=i: self.player_move(idx))
            btn.grid(row=1 + i // 3, column=i % 3)
            self.buttons.append(btn)

    def player_move(self, idx):
        if not self.game.gameRunning:
            return
        if self.game.currentPlayer != "X":
            return
        if self.game.board[idx] != "-":
            messagebox.showinfo("Movimiento inválido", "Esa casilla ya está ocupada.")
            return
        self.game.makeMove(idx)
        self.update_board()
        if self.check_end():
            return
        self.game.switchPlayer()
        self.status_label.config(text="Turno de la IA (O)...")
        self.root.after(500, self.computer_move)

    def computer_move(self):
        if not self.game.gameRunning:
            return
        try:
            position = self.game.get_gemini_move()
        except Exception as e:
            print(f"[WARN] Gemini unavailable, using random move. Reason: {e}")
            position = self.game.get_random_move()
        if position is not None:
            self.game.makeMove(position)
        self.update_board()
        if self.check_end():
            return
        self.game.switchPlayer()
        self.status_label.config(text="Tu turno (X)")

    def update_board(self):
        for i, btn in enumerate(self.buttons):
            btn.config(text=self.game.board[i])

    def check_end(self):
        if self.game.checkIfWin():
            self.update_board()
            winner = self.game.winner
            if winner == "X":
                self.status_label.config(text="¡Ganaste!")
                messagebox.showinfo("Fin del juego", "¡Felicidades, ganaste!")
            else:
                self.status_label.config(text="La IA gana")
                messagebox.showinfo("Fin del juego", "La IA gana")
            return True
        if self.game.checkIfTie():
            self.update_board()
            self.status_label.config(text="Empate")
            messagebox.showinfo("Fin del juego", "¡Es un empate!")
            return True
        return False

if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()
