# SUPER_TicTacToe

**English** | [Русский](README.ru.md)

Super Tic Tac Toe is a two-player game built with Python and Tkinter. Nine small tic-tac-toe boards form one large 3×3 board. Each move determines where your opponent plays next.

## Run the game

With Python 3 and Tkinter installed, run this command from the project folder:

```sh
python SUPER_TicTacToe.py
```

Choose **Strict Mode** or **Free Mode** in the main menu. [SUPER_TicTacToe.py](SUPER_TicTacToe.py) contains the complete game. Each mode also has a standalone version: [Free Mode.py](Free%20Mode.py) and [Strict Mode.py](Strict%20Mode.py).

## Game rules

1. X and O take turns marking empty cells. Get three marks in a row horizontally, vertically, or diagonally on a small board to claim it.
2. The position of your move determines your opponent’s next board. For example, marking the center cell sends your opponent to the center board.
3. Claim three small boards in a horizontal, vertical, or diagonal line on the large board to win.

| Mode | What happens after a small board is claimed? |
| --- | --- |
| Strict | The board closes. If your opponent is sent there, they may choose any available board. |
| Free | The board keeps its owner, and players may use its empty cells until it is full. |
