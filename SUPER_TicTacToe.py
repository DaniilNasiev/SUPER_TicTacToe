import tkinter as tk
from tkinter import messagebox

# Window setup
root = tk.Tk()
root.title("SUPER TicTacToe")
icon_image = tk.PhotoImage(file="XOicon.png")
root.iconphoto(False, icon_image)

root.configure(bg="black")
ACTIVE_COLOR = "red"
DEFAULT_COLOR = "white"
WIN_COLOR = {"X": "lightgreen", "O": "#FFC400"}
WINNING_COMBINATIONS = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Horizontal lines
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Vertical lines
        [0, 4, 8], [2, 4, 6]  # Diagonal lines
    ]

class Game_State:
    def __init__(self):

        self.current_player = "X"
        self.buttons = []

        self.framesWin = [''] * 9
        self.framesFUll = [0] * 9

        self.permission = -1
        self.winner_labels = {}
        self.turn_label = None

class Strict_Mode:
    def __init__(self, state):
        self.state = state

    def reset_game(self):
        self.state.current_player = "X"
        self.state.framesWin = [''] * 9
        self.state.framesFUll = [0] * 9
        self.state.permission = -1
        self.state.turn_label.config(text=f"Move: {self.state.current_player}", fg=WIN_COLOR[self.state.current_player])
        for label in self.state.winner_labels.values():
            label.destroy()
        self.state.winner_labels.clear()
        # Clear all buttons, restoring their default color and removing text
        for i in range(81):
            cell_idx = i % 9
            row = cell_idx // 3
            col = cell_idx % 3
            self.state.buttons[i].grid(row=row, column=col, padx=1, pady=1)
            self.state.buttons[i].config(text="", bg=ACTIVE_COLOR)

    def check_winner(self):
        for combo in WINNING_COMBINATIONS:
            a, b, c = combo
            if self.state.framesWin[a] == self.state.framesWin[b] == self.state.framesWin[c] != "":
                return True
        return False

    def check_draw(self):
        return sum(self.state.framesFUll) == 81

    def update_board_colors(self):
        for i in range(81):
            board_idx = i // 9
            if self.state.buttons[i]['text'] != '' or self.state.framesWin[board_idx] != "":
                self.state.buttons[i].config(bg=DEFAULT_COLOR)
            elif self.state.permission == -1 or self.state.permission == board_idx:
                self.state.buttons[i].config(bg=ACTIVE_COLOR)
            else:
                self.state.buttons[i].config(bg=DEFAULT_COLOR)

    def check_miniwinner(self, fr):
        for combo in WINNING_COMBINATIONS:
            a, b, c = combo
            if fr[a]["text"] == fr[b]["text"] == fr[c]["text"] != "":
                return True
        return False

    def draw_large_winner(self, idx):

        frame = self.state.buttons[idx * 9].master

        for j in range(9):
            self.state.buttons[idx * 9 + j].grid_forget()

        color = WIN_COLOR[self.state.current_player]
        lbl = tk.Label(
            frame,
            text=self.state.current_player,
            font=("Arial", 45, "bold"),
            bg=color,
            fg="black",
            width=4,
            height=2
        )
        lbl.grid(row=0, column=0, rowspan=3, columnspan=3, sticky="nsew")
        self.state.winner_labels[idx] = lbl

    def on_click(self, current_button):
        current_board = current_button // 9  # Which mini-grid the current click belongs to
        next_board = current_button % 9
        if self.state.framesWin[current_board] == "" and self.state.buttons[current_button]['text'] == "" and (self.state.permission == (current_board) or self.state.permission == -1):
            self.state.buttons[current_button]['text'] = self.state.current_player  # Write the player symbol (X or O)

            if self.check_miniwinner(self.state.buttons[current_board * 9:(current_board + 1) * 9]):  # Check for win
                self.state.framesWin[current_board] = self.state.current_player
                self.draw_large_winner(current_board)
                self.state.framesFUll[current_board] = 9
            else:
                self.state.framesFUll[current_board] += 1

            if self.state.framesFUll[next_board] == 9:
                self.state.permission = -1
            else:
                self.state.permission = next_board

            self.update_board_colors()

            if self.check_winner():
                messagebox.showinfo("WIN!", f"WIN {self.state.current_player}!")  # Window with the winner
                self.reset_game()
                return
            elif self.check_draw():
                messagebox.showinfo("DRAW!", f"DRAW!!!!")  # Window with the draw
                self.reset_game()
                return

            # Switch player
            if self.state.current_player == "X":
                self.state.current_player = "O"
            else:
                self.state.current_player = "X"

            self.state.turn_label.config(text=f"Move: {self.state.current_player}", fg=WIN_COLOR[self.state.current_player])

class Free_Mode:
    def __init__(self):
        self.root = root

        self.current_player = "X"
        self.buttons = []

        self.framesWin = [''] * 9
        self.framesFUll = [0] * 9

        self.permission = -1
        self.winner_labels = {}
        self.turn_label = None

    def reset_game(self):
        self.current_player = "X"
        self.framesWin = [''] * 9
        self.framesFUll = [0] * 9
        self.permission = -1

        self.turn_label.config(
            text=f"Move: {self.current_player}",
            fg=WIN_COLOR[self.current_player]
        )

        for button in self.buttons:
            button.config(text="", bg=ACTIVE_COLOR)

    def check_winner(self):
        for combo in WINNING_COMBINATIONS:
            a, b, c = combo
            if self.framesWin[a] == self.framesWin[b] == self.framesWin[c] != "":
                return True
        return False

    def check_miniwinner(self, fr):
        for combo in WINNING_COMBINATIONS:
            a, b, c = combo
            if fr[a]["text"] == fr[b]["text"] == fr[c]["text"] != "":
                fr[a].config(bg=WIN_COLOR[self.current_player])
                fr[b].config(bg=WIN_COLOR[self.current_player])
                fr[c].config(bg=WIN_COLOR[self.current_player])
                return True
        return False

    def check_draw(self):
        return sum(self.framesFUll) == 81

    def update_board_colors(self):
        for i in range(81):
            board_idx = i // 9

            if self.buttons[i]['bg'] in WIN_COLOR.values():
                continue
            if self.buttons[i]['text'] != '':
                self.buttons[i].config(bg=DEFAULT_COLOR)

            elif self.permission == -1 or self.permission == board_idx:
                self.buttons[i].config(bg=ACTIVE_COLOR)

            else:
                self.buttons[i].config(bg=DEFAULT_COLOR)

    def on_click(self, current_button):
        current_board = current_button // 9
        next_board = current_button % 9

        if self.buttons[current_button]['text'] == "" and (
                self.permission == current_board or self.permission == -1
        ):
            self.buttons[current_button]['text'] = self.current_player

            self.framesFUll[current_board] += 1

            if self.framesFUll[next_board] == 9:
                self.permission = -1
            else:
                self.permission = next_board

            self.update_board_colors()

            mini = self.buttons[current_board * 9:(current_board + 1) * 9]

            if self.framesWin[current_board] == '' and self.check_miniwinner(mini):
                self.framesWin[current_board] = self.current_player

            if self.check_winner():
                messagebox.showinfo("WIN!", f"WIN {self.current_player}!")
                self.reset_game()
                return

            elif self.check_draw():
                messagebox.showinfo("DRAW!", "DRAW!!!!")
                self.reset_game()
                return

            self.current_player = "O" if self.current_player == "X" else "X"

            self.turn_label.config(
                text=f"Move: {self.current_player}",
                fg=WIN_COLOR[self.current_player]
            )

    def game_start(self):
        for i in range(9):
            frame = tk.Frame(self.root, bg="black", bd=3)

            frame.grid(row=i // 3, column=i % 3, padx=5, pady=5)

            for j in range(9):
                button = tk.Button(
                    frame,
                    text="",
                    font=("Arial", 20),
                    width=3,
                    height=1,
                    bg= ACTIVE_COLOR,
                )

                button.grid(row=j // 3, column=j % 3, padx=1, pady=1)

                count = (i * 9) + j

                button.config(command=lambda idx=count: self.on_click(idx))

                self.buttons.append(button)

        bottom_frame = tk.Frame(self.root, bg="black")
        bottom_frame.grid(row=3, column=0, columnspan=3, sticky="we", pady=10)

        reset_button = tk.Button(
            bottom_frame,
            text="Restart",
            font=("Arial", 20, "bold"),
            bg="blue",
            fg="white",
            command=self.reset_game
        )
        reset_button.pack(side="left", expand=True, fill="x", padx=5)

        self.turn_label = tk.Label(
            bottom_frame,
            text=f"Move: {self.current_player}",
            font=("Arial", 14, "bold"),
            bg="black",
            fg=WIN_COLOR[self.current_player],
            padx=15
        )
        self.turn_label.pack(side="right")

MODE = {1: Strict_Mode, 2: Free_Mode}

def game_start(k):
    menu_frame.destroy()
    state = Game_State()
    game = MODE[k](state)
    for i in range(9):
        frame = tk.Frame(
            root,
            bg="black",
            bd=3
        )

        frame.grid(
            row=i//3,
            column=i%3,
            padx=5,
            pady=5
        )
        # 9 small buttons inside the grid
        for j in range(9):
            button = tk.Button(
                frame,
                text="",
                font=("Arial", 20),
                width=3,
                height=1,
                bg=ACTIVE_COLOR,
            )

            button.grid(
                row=j//3,
                column=j%3,
                padx=1,
                pady=1
            )
            count = (i * 9) + j
            button.config(
                command=lambda idx=count: game.on_click(idx)
            )
            state.buttons.append(button)  # Add button to the list

    bottom_frame = tk.Frame(root, bg="black")
    bottom_frame.grid(row=3, column=0, columnspan=3, sticky="we", pady=10)

    reset_button = tk.Button(
        bottom_frame,
        text="Restart",
        font=("Arial", 20, "bold"),
        bg="blue",
        fg="white",
        activeforeground="white",
        bd=0,
        relief="flat",
        pady=8,
        command=game.reset_game
    )
    reset_button.pack(side="left", expand=True, fill="x", padx=5)

    # Индикатор текущего хода (рядом с кнопкой перезапуска)
    state.turn_label = tk.Label(
        bottom_frame,
        text=f"Move: {state.current_player}",
        font=("Arial", 14, "bold"),
        bg="black",
        fg=WIN_COLOR[state.current_player],
        padx=15
    )

    state.turn_label.pack(side="right")

def FreeMode():
    menu_frame.destroy()
    game = Free_Mode()
    game.game_start()

# Create startup menu widgets
menu_frame = tk.Frame(root, bg="black")
menu_frame.pack(padx=20, pady=20)

title_label = tk.Label(
    menu_frame,
    text="SUPER TicTacToe",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="black"
)

title_label.pack(pady=40)

strict_button = tk.Button(
    menu_frame,
    text="Strict Mode",
    font=("Arial", 16, "bold"),
    bg="red",
    fg="white",
    activebackground="darkred",
    activeforeground="white",
    width=15,
    height=2,
    command=lambda i=1: game_start(1)
)
strict_button.pack(pady=20)

free_button = tk.Button(
    menu_frame,
    text="Free Mode",
    font=("Arial", 16, "bold"),
    bg="blue",
    fg="white",
    activebackground="darkred",
    activeforeground="white",
    width=15,
    height=2,
    command=FreeMode
)
free_button.pack(pady=20)

settings_button = tk.Button(
    menu_frame,
    text="Game Settings",
    font=("Arial", 16, "bold"),
    bg="blue",
    fg="white",
    activebackground="darkred",
    activeforeground="white",
    width=15,
    height=2,
)
settings_button.pack(pady=20)

# Start the main loop of the program
root.mainloop()