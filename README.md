# Tic-Tac-Toe vs AI (Gemini/Ollama)

Play Tic-Tac-Toe against an AI powered by Google Gemini or Ollama (local LLM) using Python.  
Includes both a console and a graphical (Tkinter) interface.

## Features

- Play as "X" against the AI ("O")
- Console and GUI (window) modes
- AI move selection via Google Gemini API or Ollama (local LLM)
- Shared game logic for easy maintenance

## Requirements

- Python 3.11+ (with Tcl/Tk support for GUI)
- [google-generativeai](https://pypi.org/project/google-generativeai/) (for Gemini AI)
- [Ollama](https://ollama.com/) (optional, for local LLMs)

## Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/yourusername/tictactoe-ai.git
   cd tictactoe-ai
   ```

2. **Create and activate a virtual environment (recommended):**
   ```bash
   python -m venv .venv
   # On Windows CMD/PowerShell:
   .venv\Scripts\activate
   # On Git Bash:
   source .venv/Scripts/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install google-generativeai
   ```

4. **Set up Gemini API key:**
   - Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey)
   - Set it as an environment variable:
     - On Windows CMD/PowerShell:
       ```powershell
       $env:GEMINI_API_KEY="YOUR_API_KEY_HERE"
       ```
     - On Git Bash:
       ```bash
       export GEMINI_API_KEY="YOUR_API_KEY_HERE"
       ```

## Running the Game

### Console Version

```bash
python tictactoe.py
```
- Play by entering numbers 1-9 in the terminal.

### GUI Version

```bash
python tictactoe_gui.py
```
- A window will pop up.
- Click on the cells to make your move.
- The AI will respond automatically.
