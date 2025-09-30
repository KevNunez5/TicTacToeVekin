
import random
import requests
import google.generativeai as genai
import os

api_key = "AIzaSyBFcxw_8jQMQcQWk_D1N38Y44LgJR4WXC0"
board = ["-", "-", "-",
        "-", "-", "-",
        "-", "-", "-"]
currentPlayer = "X"
winner = None
gameRunning = True

# game board
def printBoard(board):
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("---------")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("---------")
    print(board[6] + " | " + board[7] + " | " + board[8])


# take player input
def playerInput(board):
    inp = int(input("Select a spot 1-9: "))
    if board[inp-1] == "-":
        board[inp-1] = currentPlayer
    else:
        print("Oops player is already at that spot.")



# Console interface using tictactoe_logic
from tictactoe_logic import TicTacToe

def playerInput(game):
    while True:
        try:
            inp = int(input("Select a spot 1-9: "))
            if 1 <= inp <= 9 and game.makeMove(inp-1):
                break
            else:
                print("Oops, that spot is already taken or invalid.")
        except ValueError:
            print("Please enter a valid number 1-9.")

def computer(game):
    if game.currentPlayer == "O":
        # Use Gemini if available, else random
        try:
            position = game.get_gemini_move()
        except Exception as e:
            print(f"[WARN] Gemini unavailable, using random move. Reason: {e}")
            position = game.get_random_move()
        if position is not None:
            game.makeMove(position)

print("\n¡Bienvenido a Tic-Tac-Toe contra la IA! El modelo Gemini/Ollama jugará como 'O'.\n")
game = TicTacToe()
while game.gameRunning:
    game.printBoard()
    playerInput(game)
    if game.checkIfWin():
        game.printBoard()
        print(f"The winner is {game.winner}!")
        break
    if game.checkIfTie():
        game.printBoard()
        print("It is a tie!")
        break
    game.switchPlayer()
    computer(game)
    if game.checkIfWin():
        game.printBoard()
        print(f"The winner is {game.winner}!")
        break
    if game.checkIfTie():
        game.printBoard()
        print("It is a tie!")
        break
    if game.switchPlayer():
        print(f"The winner is {winner}!")

        gameRunning = False


