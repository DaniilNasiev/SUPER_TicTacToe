# SUPER_TicTacToe
Super Tic Tac Toe game in Python Tkinter

The main game engine and core logic are contained within the **`SUPER_TicTacToe.py`** file, which includes the complete game implementation.

This repository features different game variations:
* **`Free Mode.py`**
* **`Strict Mode.py`**
  
**GAME RULES**
* GOAL:
Capture three mini-fields in a row on the big field:
  - horizontally;
  - vertically;
  - diagonally.
The player who first completes such a line wins.

* HOW TO PLAY:
Each mini-field follows standard Tic-Tac-Toe rules.
Players take turns placing their symbol — X or O.
If a player gets three of their symbols in a row inside
a mini-field, they capture that mini-field.
Once captured, a mini-field belongs to that player.

* CHOOSING THE NEXT FIELD:
The mini-field where the opponent must play next is
determined by the cell chosen in the previous move.
For example: if a player places their symbol in cell 5
of any mini-field, the opponent must make their next
move in mini-field 5 of the big grid.

* STRICT MODE:
Players cannot make moves in an already won mini-field.
If the required mini-field is already won, the player
may choose any free mini-field.

* FREE MODE:
Players continue making moves in a mini-field until it
is completely filled, even if it has already been won.
