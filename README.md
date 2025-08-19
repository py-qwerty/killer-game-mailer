# Assassin Game Email Sender

This Python script automates the assignment and notification of secret missions for the party game "El Juego del Asesino" (The Assassin Game). Each player receives an email with their target and a fun way to "eliminate" them.

## Features

- Random assignment of targets and missions
- Supports "normal" and "spicy" (picante) modes
- Sends personalized emails to each player
- Option to run in dry-run mode (no emails sent)
- Saves assignments to a JSON file for reference

## Requirements

- Python 3.7+
- A Gmail account with [App Passwords](https://support.google.com/accounts/answer/185833?hl=en) enabled
- `players.json` file with player data
- `how_to_kill.txt` file with mission ideas

## Setup

1. **Clone the repository** and place `game.py` in your project folder.

2. **Create `players.json`** with the following structure:
    ```json
    {
      "players": [
        {"name": "Player One", "email": "player1@example.com"},
        {"name": "Player Two", "email": "player2@example.com"}
      ]
    }
    ```

3. **Create `how_to_kill.txt`** with one mission per line, for example:
    ```
    Make your target say the word "banana"
    Get your target to dance
    ```

4. **Configure your email credentials** in the `obtener_configuracion()` function in `game.py`:
    - `EMAIL_USER`: Your Gmail address
    - `EMAIL_PASS`: Your Gmail App Password

## Usage

Run the script from the terminal:

```bash
python game.py
# or for dry-run mode
python game.py --dry-run
```
