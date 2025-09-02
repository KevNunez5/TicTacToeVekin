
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


# check for win or tie
def checkHorizontle(board):
    global winner
    if board[0] == board[1] == board[2] and board[0] != "-":
        winner = board[0]
        return True
    elif board[3] == board[4] == board[5] and board[3] != "-":
        winner = board[3]
        return True
    elif board[6] == board[7] == board[8] and board[6] != "-":
        winner = board[6]
        return True

def checkRow(board):
    global winner
    if board[0] == board[3] == board[6] and board[0] != "-":
        winner = board[0]
        return True
    elif board[1] == board[4] == board[7] and board[1] != "-":
        winner = board[1]
        return True
    elif board[2] == board[5] == board[8] and board[2] != "-":
        winner = board[3]
        return True


def checkDiag(board):
    global winner
    if board[0] == board[4] == board[8] and board[0] != "-":
        winner = board[0]
        return True
    elif board[2] == board[4] == board[6] and board[4] != "-":
        winner = board[2]
        return True


def checkIfWin(board):
    global gameRunning
    if checkHorizontle(board):
        printBoard(board)
        print(f"The winner is {winner}!")
        gameRunning = False

    elif checkRow(board):
        printBoard(board)
        print(f"The winner is {winner}!")
        gameRunning = False

    elif checkDiag(board):
        printBoard(board)
        print(f"The winner is {winner}!")
        gameRunning = False


def checkIfTie(board):
    global gameRunning
    if "-" not in board:
        printBoard(board)
        print("It is a tie!")
        gameRunning = False


# switch player
def switchPlayer():
    global currentPlayer
    if currentPlayer == "X":
        currentPlayer = "O"
    else:
        currentPlayer = "X"



# Call API
def get_gemini_move(board):
    # Set your Gemini API key (store it in an environment variable for safety)
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[ERROR] No Gemini API key found. Set GEMINI_API_KEY environment variable.")
        return None
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-pro")
    board_str = '\n'.join([
        f'{board[0]}|{board[1]}|{board[2]}',
        f'{board[3]}|{board[4]}|{board[5]}',
        f'{board[6]}|{board[7]}|{board[8]}'
    ])
    prompt = (
        "Eres un jugador experto de Tic-Tac-Toe. "
        "El tablero actual es:\n" + board_str +
        "\nJuegas como 'O'. Indica el número (1-9) de la casilla donde pondrías tu ficha para ganar o evitar perder. "
        "Responde solo con el número."
    )
    print("\n[INFO] Solicitando jugada a Gemini (Google AI)...")
    print("[INFO] Prompt enviado a Gemini:")
    print(prompt)
    for attempt in range(3):
        if attempt > 0:
            prompt += f"\nNota: El número que elegiste antes ya está ocupado. Por favor elige una casilla vacía."
        try:
            response = model.generate_content(prompt)
            text = response.text.strip()
            print(f"[INFO] Respuesta cruda de Gemini: '{text}'")
            for c in text:
                if c.isdigit() and 1 <= int(c) <= 9:
                    idx = int(c) - 1
                    print(f"[INFO] Gemini eligió la casilla: {c}")
                    if board[idx] == "-":
                        return idx
                    else:
                        print(f"[WARN] Gemini eligió una casilla ocupada: {c}. Se le pedirá que elija otra.")
                        break
            else:
                print("[WARN] No se encontró un número válido en la respuesta de Gemini. Se intentará de nuevo.")
        except Exception as e:
            print(f"[ERROR] Error contactando la API de Gemini: {e}")
            break
    print("[ERROR] Gemini no pudo elegir una casilla válida tras varios intentos. Se usará un movimiento aleatorio.")
    empty = [i for i, v in enumerate(board) if v == "-"]
    return random.choice(empty) if empty else None

def computer(board):
    global currentPlayer
    if currentPlayer == "O":
        position = get_gemini_move(board)
        if position is not None and board[position] == "-":
            board[position] = "O"
            switchPlayer()



print("\n¡Bienvenido a Tic-Tac-Toe contra Gemma3! El modelo Gemma3 de Ollama está corriendo y jugará como 'O'.\n")
while gameRunning:
    printBoard(board)
    playerInput(board)
    checkIfWin(board)
    checkIfTie(board)
    switchPlayer()
    computer(board)
    checkIfWin(board)
    checkIfTie(board)


