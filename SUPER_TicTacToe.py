import tkinter as tk
from pathlib import Path
from tkinter import messagebox

# Window setup
root = tk.Tk()
root.title("SUPER TicTacToe")
icon_path = Path(__file__).parent / "packaging" / "SUPER_TicTacToe-transparent.ico"
if root.tk.call("tk", "windowingsystem") == "win32" and icon_path.is_file():
    root.iconbitmap(default=str(icon_path))

root.configure(bg="black")
ACTIVE_COLOR = "red"
DEFAULT_COLOR = "white"
WIN_COLOR = {"X": "lightgreen", "O": "#FFC400"}
WINNING_COMBINATIONS = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Horizontal lines
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Vertical lines
        [0, 4, 8], [2, 4, 6]  # Diagonal lines
    ]
FirstMove = 'X'

current_lang = 'en'
LANG = {
    'en': {
        'language_button': 'Language: EN',
        'strict_mode': 'Strict Mode',
        'free_mode': 'Free Mode',
        'rule': 'Rule',
        'game_setting': 'Game Setting',
        'first_move': 'First Move: {}',
        'return': 'Return',
        'restart': 'Restart',
        'main_menu': 'Main Menu',
        'move': 'Move',
        'rules_title': 'Rules',
        'win_title': 'WIN!',
        'win_msg': 'WIN {}!',
        'draw_title': 'DRAW!',
        'draw_msg': 'DRAW!!!!',
        'rules_text': """GOAL
Capture three mini-fields in a row on the big field:
  - horizontally;
  - vertically;
  - diagonally.
The player who first completes such a line wins.

HOW TO PLAY
Each mini-field follows standard Tic-Tac-Toe rules.
Players take turns placing their symbol — X or O.
If a player gets three of their symbols in a row inside
a mini-field, they capture that mini-field.
Once captured, a mini-field belongs to that player.

CHOOSING THE NEXT FIELD
The mini-field where the opponent must play next is
determined by the cell chosen in the previous move.
For example: if a player places their symbol in cell 5
of any mini-field, the opponent must make their next
move in mini-field 5 of the big grid.

STRICT MODE
Players cannot make moves in an already won mini-field.
If the required mini-field is already won, the player
may choose any free mini-field.

FREE MODE
Players continue making moves in a mini-field until it
is completely filled, even if it has already been won."""
    },
    'ru': {
        'language_button': 'Язык: RU',
        'strict_mode': 'Строгий режим',
        'free_mode': 'Свободный режим',
        'rule': 'Правила',
        'game_setting': 'Настройки игры',
        'first_move': 'Первый ход: {}',
        'return': 'Назад',
        'restart': 'Новая Игра',
        'main_menu': 'Главное Меню',
        'move': 'Ход',
        'rules_title': 'Правила',
        'win_title': 'ПОБЕДА!',
        'win_msg': 'ПОБЕДИЛ {}!',
        'draw_title': 'НИЧЬЯ!',
        'draw_msg': 'НИЧЬЯ!!!!',
        'rules_text': """ЦЕЛЬ ИГРЫ
Захватить три мини-поля подряд на большом поле:
  - по горизонтали;
  - по вертикали;
  - по диагонали.
Игрок, первым собравший любую такую линию, побеждает.

ПРАВИЛА ИГРЫ
В каждом мини-поле действуют обычные правила
крестиков-ноликов. Игроки по очереди ставят X или O.
Если игрок собирает линию из трёх одинаковых символов,
он выигрывает это мини-поле.
Выигранное мини-поле считается захваченным.

ВЫБОР СЛЕДУЮЩЕГО ПОЛЯ
Мини-поле, в котором должен ходить соперник,
определяется клеткой предыдущего хода.
Например: если игрок поставил символ в клетку 5
любого мини-поля, то его соперник обязан сделать следующий
ход в 5-м мини-поле большого поля.

СТРОГИЙ РЕЖИМ
Игроки не могут ходить в уже выигранном мини-поле.
Если нужное мини-поле уже выиграно, игрок может
выбрать любое свободное мини-поле.

СВОБОДНЫЙ РЕЖИМ
Игроки должны ходить в мини-поле до тех пор,
пока оно не заполнится полностью, даже если оно
уже выиграно."""
    }
}

class GameState:
    def __init__(self):
        self.current_player = FirstMove
        self.buttons = []

        self.framesWin = [''] * 9
        self.framesFUll = [0] * 9

        self.permission = -1
        self.winner_labels = {}
        self.turn_label = None

    def reset_game(self):
        self.current_player = FirstMove
        self.framesWin = [''] * 9
        self.framesFUll = [0] * 9
        self.permission = -1
        self.turn_label.config(text=f"{LANG[current_lang]['move']}: {self.current_player}", fg=WIN_COLOR[self.current_player])

        for label in self.winner_labels.values():
            label.destroy()

        self.winner_labels.clear()
        # Clear all buttons, restoring their default color and removing text
        for i in range(81):
            cell_idx = i % 9
            row = cell_idx // 3
            col = cell_idx % 3
            self.buttons[i].grid(row=row, column=col, padx=1, pady=1)
            self.buttons[i].config(text="", bg=ACTIVE_COLOR)

    def check_winner(self):
        for combo in WINNING_COMBINATIONS:
            a, b, c = combo
            if self.framesWin[a] == self.framesWin[b] == self.framesWin[c] != "":
                return True
        return False

    def check_draw(self):
        return sum(self.framesFUll) == 81

class StrictMode:
    def __init__(self, state):
        self.state = state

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
        if self.state.framesWin[current_board] == "" and self.state.buttons[current_button]['text'] == "" and (self.state.permission == current_board or self.state.permission == -1):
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

            if self.state.check_winner():
                messagebox.showinfo(LANG[current_lang]['win_title'], LANG[current_lang]['win_msg'].format(self.state.current_player))  # Window with the winner
                self.state.reset_game()
                return
            elif self.state.check_draw():
                messagebox.showinfo(LANG[current_lang]['draw_title'], LANG[current_lang]['draw_msg'])  # Window with the draw
                self.state.reset_game()
                return

            # Switch player
            if self.state.current_player == "X":
                self.state.current_player = "O"
            else:
                self.state.current_player = "X"

            self.state.turn_label.config(text=f"{LANG[current_lang]['move']}: {self.state.current_player}", fg=WIN_COLOR[self.state.current_player])

class FreeMode:
    def __init__(self, state):
        self.state = state

    def check_miniwinner(self, fr):
        for combo in WINNING_COMBINATIONS:
            a, b, c = combo
            if fr[a]["text"] == fr[b]["text"] == fr[c]["text"] != "":
                fr[a].config(bg=WIN_COLOR[self.state.current_player])
                fr[b].config(bg=WIN_COLOR[self.state.current_player])
                fr[c].config(bg=WIN_COLOR[self.state.current_player])
                return True
        return False

    def update_board_colors(self):
        for i in range(81):
            board_idx = i // 9

            if self.state.buttons[i]['bg'] in WIN_COLOR.values():
                continue
            if self.state.buttons[i]['text'] != '':
                self.state.buttons[i].config(bg=DEFAULT_COLOR)

            elif self.state.permission == -1 or self.state.permission == board_idx:
                self.state.buttons[i].config(bg=ACTIVE_COLOR)

            else:
                self.state.buttons[i].config(bg=DEFAULT_COLOR)

    def on_click(self, current_button):
        current_board = current_button // 9
        next_board = current_button % 9

        if self.state.buttons[current_button]['text'] == "" and (self.state.permission == current_board or self.state.permission == -1):
            self.state.buttons[current_button]['text'] = self.state.current_player

            self.state.framesFUll[current_board] += 1

            if self.state.framesFUll[next_board] == 9:
                self.state.permission = -1
            else:
                self.state.permission = next_board

            self.update_board_colors()


            if self.state.framesWin[current_board] == '' and self.check_miniwinner(self.state.buttons[current_board * 9:(current_board + 1) * 9]):  # Check for win
                self.state.framesWin[current_board] = self.state.current_player

            if self.state.check_winner():
                messagebox.showinfo(LANG[current_lang]['win_title'], LANG[current_lang]['win_msg'].format(self.state.current_player))
                self.state.reset_game()
                return

            elif self.state.check_draw():
                messagebox.showinfo(LANG[current_lang]['draw_title'], LANG[current_lang]['draw_msg'])
                self.state.reset_game()
                return

            # Switch player
            if self.state.current_player == "X":
                self.state.current_player = "O"
            else:
                self.state.current_player = "X"

            self.state.turn_label.config(text=f"{LANG[current_lang]['move']}: {self.state.current_player}", fg=WIN_COLOR[self.state.current_player])

MODE = {1: StrictMode, 2: FreeMode}

def game_start(m):
    menu_frame.destroy()
    state = GameState()
    game = MODE[m](state)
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
        text=LANG[current_lang]['restart'],
        font=("Arial", 20, "bold"),
        bg="blue",
        fg="white",
        activeforeground="white",
        bd=0,
        relief="flat",
        pady=8,
        command=state.reset_game
    )
    reset_button.pack(side="left", expand=True, fill="x", padx=5)

    # Индикатор текущего хода (рядом с кнопкой перезапуска)
    state.turn_label = tk.Label(
        bottom_frame,
        text=f"{LANG[current_lang]['move']}: {state.current_player}",
        font=("Arial", 14, "bold"),
        bg="black",
        fg=WIN_COLOR[state.current_player],
        padx=15
    )

    state.turn_label.pack(side="right")

    bottom_frame = tk.Frame(root, bg="black")
    bottom_frame.grid(row=4, column=0, columnspan=3, sticky="we", pady=10)

    return_button = tk.Button(
        bottom_frame,
        text=LANG[current_lang]['main_menu'],
        font=("Arial", 20, "bold"),
        bg="green",
        fg="white",
        activeforeground="white",
        bd=0,
        relief="flat",
        pady=8,
        command=create_menu
    )
    return_button.pack(side="left", expand=True, fill="x", padx=5)

menu_frame = tk.Frame(root, bg="black")

def create_menu():
    global menu_frame
    for widget in root.winfo_children():
        widget.destroy()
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
        text=LANG[current_lang]['strict_mode'],
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=lambda: game_start(1)
    )
    strict_button.pack(pady=20)

    free_button = tk.Button(
        menu_frame,
        text=LANG[current_lang]['free_mode'],
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=lambda: game_start(2)
    )
    free_button.pack(pady=20)

    rule_button = tk.Button(
        menu_frame,
        text=LANG[current_lang]['rule'],
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=rule
    )
    rule_button.pack(pady=20)

    gameset_button = tk.Button(
        menu_frame,
        text=LANG[current_lang]['game_setting'],
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=settinggame
    )
    gameset_button.pack(pady=20)

def rule():
    rules_window = tk.Toplevel(root)
    rules_window.title(LANG[current_lang]['rules_title'])
    rules_window.geometry("520x480")
    rules_window.configure(bg="black")

    text = tk.Text(
        rules_window,
        wrap="word",
        font=("Arial", 11),
        bg="#1a1a1a",
        fg="white",
        padx=15,
        pady=15,
        relief="flat",
        bd=0
    )
    text.pack(expand=True, fill="both", padx=10, pady=10)

    text.insert("1.0", LANG[current_lang]['rules_text'])
    text.config(state="disabled")
    return

def settinggame():
    menu_frame.destroy()

    setting_frame = tk.Frame(root, bg="black")
    setting_frame.pack(padx=20, pady=20)

    def toggle_language():
        global current_lang
        current_lang = 'ru' if current_lang == 'en' else 'en'
        language_button.config(text=LANG[current_lang]['language_button'])
        FirstMove_button.config(text=LANG[current_lang]['first_move'].format(FirstMove))
        return_button.config(text=LANG[current_lang]['return'])

    def toggle_first_move():
        global FirstMove
        FirstMove = 'O' if FirstMove == 'X' else 'X'
        FirstMove_button.config(text=LANG[current_lang]['first_move'].format(FirstMove))

    language_button = tk.Button(
        setting_frame,
        text=LANG[current_lang]['language_button'],
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=toggle_language
    )
    language_button.pack(pady=20)

    FirstMove_button = tk.Button(
        setting_frame,
        text=LANG[current_lang]['first_move'].format(FirstMove),
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=toggle_first_move
    )
    FirstMove_button.pack(pady=20)

    return_button = tk.Button(
        setting_frame,
        text=LANG[current_lang]['return'],
        font=("Arial", 16, "bold"),
        bg="blue",
        fg="white",
        activebackground="darkred",
        activeforeground="white",
        width=15,
        height=2,
        command=create_menu
    )
    return_button.pack(pady=20)

create_menu()
# Start the main loop of the program
root.mainloop()
