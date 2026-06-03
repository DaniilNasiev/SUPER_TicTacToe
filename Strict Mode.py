import tkinter as tk
from tkinter import messagebox

# Window setup
root = tk.Tk()
root.title("SUPER TicTacToe")
icon_image = tk.PhotoImage(file="XOicon.png")
root.iconphoto(False, icon_image)

current_player = "X"  # "X" moves first
buttons = []  # Here we will store all the buttons
root.configure(bg="black")
framesWin = [''] * 9
framesFUll = [0] * 9
permission = -1
ACTIVE_COLOR = "red"
DEFAULT_COLOR = "white"
WIN_COLOR = {"X": "lightgreen", "O": "#FFC400"}
winner_labels = {}
winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Horizontal lines
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Vertical lines
        [0, 4, 8], [2, 4, 6]  # Diagonal lines
    ]
turn_label = None

def reset_game():
    global current_player, permission, framesWin, buttons, framesFUll, turn_label
    current_player = "X"
    framesWin = [''] * 9
    framesFUll = [0] * 9
    permission = -1
    turn_label.config(text=f"Move: {current_player}", fg=WIN_COLOR[current_player])
    for label in winner_labels.values():
        label.destroy()
    winner_labels.clear()
    # Clear all buttons, restoring their default color and removing text
    for i in range(81):
        cell_idx = i % 9
        row = cell_idx // 3
        col = cell_idx % 3
        buttons[i].grid(row=row, column=col, padx=1, pady=1)
        buttons[i].config(text="", bg=ACTIVE_COLOR)

def check_winner():
    for combo in winning_combinations:
        a, b, c = combo
        if framesWin[a] == framesWin[b]== framesWin[c] != "":
            return True
    return False

def check_miniwinner(fr):
    for combo in winning_combinations:
        a, b, c = combo
        if fr[a]["text"] == fr[b]["text"] == fr[c]["text"] != "":
            fr[a].config(bg=WIN_COLOR[current_player])
            fr[b].config(bg=WIN_COLOR[current_player])
            fr[c].config(bg=WIN_COLOR[current_player])
            return True
    return False

def check_draw():
    return sum(framesFUll) == 81

def update_board_colors():
    for i in range(81):
        board_idx = i // 9
        if buttons[i]['bg'] in WIN_COLOR.values():
            continue
        if buttons[i]['text'] != '' or framesWin[board_idx] != "":
            buttons[i].config(bg=DEFAULT_COLOR)
        elif permission == -1 or permission == board_idx:
            buttons[i].config(bg=ACTIVE_COLOR)
        else:
            buttons[i].config(bg=DEFAULT_COLOR)


def draw_large_winner(idx):
    global winner_labels

    frame = buttons[idx * 9].master

    for j in range(9):
        buttons[idx * 9 + j].grid_forget()

    color = WIN_COLOR[current_player]
    lbl = tk.Label(
        frame,
        text=current_player,
        font=("Arial", 45, "bold"),
        bg=color,
        fg="black",
        width=4,
        height=2
    )
    lbl.grid(row=0, column=0, rowspan=3, columnspan=3, sticky="nsew")
    winner_labels[idx] = lbl

def on_click(current_button):
    global current_player, permission
    current_board = current_button // 9  # Which mini-grid the current click belongs to
    next_board = current_button % 9

    if framesWin[current_board] == "" and buttons[current_button]['text'] == "" and (permission == (current_board) or permission == -1):
        buttons[current_button]['text'] = current_player  # Write the player symbol (X or O)

        if check_miniwinner(buttons[current_board * 9:(current_board + 1) * 9]):  # Check for win
            framesWin[current_board] = current_player
            draw_large_winner(current_board)
            framesFUll[current_board] = 9
        else:
            framesFUll[current_board] += 1

        if framesFUll[next_board] == 9:
            permission = -1
        else:
            permission = next_board

        update_board_colors()

        if check_winner():
            messagebox.showinfo("WIN!", f"WIN {current_player}!")  # Window with the winner
            reset_game()
            return
        elif check_draw():
            messagebox.showinfo("DRAW!", f"DRAW!!!!")  # Window with the draw
            reset_game()
            return

        # Switch player
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

        turn_label.config(text=f"Move: {current_player}", fg=WIN_COLOR[current_player])

def game_start():
    global turn_label
    menu_frame.destroy()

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
                command=lambda idx=count: on_click(idx)
            )
            buttons.append(button)  # Add button to the list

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
        command=reset_game
    )
    reset_button.pack(side="left", expand=True, fill="x", padx=5)

    # Индикатор текущего хода (рядом с кнопкой перезапуска)
    turn_label = tk.Label(
        bottom_frame,
        text=f"Move: {current_player}",
        font=("Arial", 14, "bold"),
        bg="black",
        fg=WIN_COLOR[current_player],
        padx=15
    )

    turn_label.pack(side="right")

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

start_button = tk.Button(
    menu_frame,
    text="GAME START",
    font=("Arial", 16, "bold"),
    bg="red",
    fg="white",
    activebackground="darkred",
    activeforeground="white",
    width=15,
    height=2,
    command=game_start
)
start_button.pack(pady=20)

# Start the main loop of the program
root.mainloop()