# tictactoe_logic.py
# Core logic for Tic-Tac-Toe game, to be shared by console and GUI interfaces

import random
import os

# If using Gemini, import here (optional, can be commented if not needed)
try:
    import google.generativeai as genai
except ImportError:
    genai = None

class TicTacToe:
    def __init__(self):
        self.board = ["-"] * 9
        self.currentPlayer = "X"
        self.winner = None
        self.gameRunning = True

    def printBoard(self):
        # For console use only
        print(self.board[0] + " | " + self.board[1] + " | " + self.board[2])
        print("---------")
        print(self.board[3] + " | " + self.board[4] + " | " + self.board[5])
        print("---------")
        print(self.board[6] + " | " + self.board[7] + " | " + self.board[8])

    def makeMove(self, idx):
        if self.board[idx] == "-":
            self.board[idx] = self.currentPlayer
            return True
        return False

    def checkHorizontle(self):
        b = self.board
        for i in [0, 3, 6]:
            if b[i] == b[i+1] == b[i+2] and b[i] != "-":
                self.winner = b[i]
                return True
        return False

    def checkRow(self):
        b = self.board
        for i in range(3):
            if b[i] == b[i+3] == b[i+6] and b[i] != "-":
                self.winner = b[i]
                return True
        return False

    def checkDiag(self):
        b = self.board
        if b[0] == b[4] == b[8] and b[0] != "-":
            self.winner = b[0]
            return True
        if b[2] == b[4] == b[6] and b[2] != "-":
            self.winner = b[2]
            return True
        return False

    def checkIfWin(self):
        if self.checkHorizontle() or self.checkRow() or self.checkDiag():
            self.gameRunning = False
            return True
        return False

    def checkIfTie(self):
        if "-" not in self.board and not self.winner:
            self.gameRunning = False
            return True
        return False

    def switchPlayer(self):
        self.currentPlayer = "O" if self.currentPlayer == "X" else "X"

    def getAvailableMoves(self):
        return [i for i, v in enumerate(self.board) if v == "-"]

    def reset(self):
        self.__init__()

    # AI move using Gemini (if configured)
    def get_gemini_move(self):
        if not genai:
            raise ImportError("google-generativeai is not installed.")
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise RuntimeError("No Gemini API key found. Set GEMINI_API_KEY environment variable.")
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel("gemini-pro")
        board_str = '\n'.join([
            f'{self.board[0]}|{self.board[1]}|{self.board[2]}',
            f'{self.board[3]}|{self.board[4]}|{self.board[5]}',
            f'{self.board[6]}|{self.board[7]}|{self.board[8]}'
        ])
        prompt = (
            "Eres un jugador experto de Tic-Tac-Toe. "
            "El tablero actual es:\n" + board_str +
            "\nJuegas como 'O'. Indica el número (1-9) de la casilla donde pondrías tu ficha para ganar o evitar perder. "
            "Responde solo con el número."
        )
        for attempt in range(3):
            if attempt > 0:
                prompt += f"\nNota: El número que elegiste antes ya está ocupado. Por favor elige una casilla vacía."
            try:
                response = model.generate_content(prompt)
                text = response.text.strip()
                for c in text:
                    if c.isdigit() and 1 <= int(c) <= 9:
                        idx = int(c) - 1
                        if self.board[idx] == "-":
                            return idx
                        break
            except Exception as e:
                print(f"[ERROR] Error contactando la API de Gemini: {e}")
                break
        # Fallback: pick a random move
        empty = self.getAvailableMoves()
        return random.choice(empty) if empty else None

    # AI move using random (for fallback or testing)
    def get_random_move(self):
        empty = self.getAvailableMoves()
        return random.choice(empty) if empty else None
