# SUPER_TicTacToe

**English** | [Русский](README.ru.md)

Super Tic Tac Toe is a two-player game. Nine small tic-tac-toe boards form one large 3×3 board. Each move determines where your opponent plays next.

[![Download for Windows](https://img.shields.io/badge/Download-Windows-0078D6?style=for-the-badge&logo=windows)](https://github.com/DaniilNasiev/SUPER_TicTacToe/releases/latest/download/SUPER_TicTacToe.exe)

![Empty game board](screenshots/empty-board.png)

**GOAL GAME**

Capture three mini-fields in a row on the big field:
  - horizontally;
  - vertically;
  - diagonally. The player who first completes such a line wins.


![X wins across the middle row](screenshots/winning-row.png)

**GAME RULES**

- HOW TO PLAY: Each mini-field follows standard Tic-Tac-Toe rules. Players take turns placing their symbol — X or O. If a player gets three of their symbols in a row inside a mini-field, they capture that mini-field. Once captured, a mini-field belongs to that player.
- CHOOSING THE NEXT FIELD: The mini-field where the opponent must play next is determined by the cell chosen in the previous move. For example: if a player places their symbol in cell 5 of any mini-field, the opponent must make their next move in mini-field 5 of the big grid.

**GAME MODE**

- STRICT MODE: Players cannot make moves in an already won mini-field. If the required mini-field is already won, the player may choose any free mini-field.
- FREE MODE: Players continue making moves in a mini-field until it is completely filled, even if it has already been won.

![Main menu with Strict Mode and Free Mode](screenshots/main-menu.png)

## Run the game

With Python 3 and Tkinter installed, run this command from the project folder:

```sh
python SUPER_TicTacToe.py
```

Choose **Strict Mode** or **Free Mode** in the main menu. [SUPER_TicTacToe.py](SUPER_TicTacToe.py) contains the complete game. Each mode also has a standalone version: [Free Mode.py](Free%20Mode.py) and [Strict Mode.py](Strict%20Mode.py).

