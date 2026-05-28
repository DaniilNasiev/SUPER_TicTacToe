import tkinter as tk
from tkinter import messagebox

# Настройка окна
root = tk.Tk()
root.title("СУПЕР Крестики-Нолики")
icon_image = tk.PhotoImage(file="XOicon.png")
root.iconphoto(False, icon_image)

current_player = "X"  # Первым ходит "X"
buttons = []  # Сюда будем сохранять все кнопки
root.configure(bg="black")
framesWin = [''] * 9
fremesFall = [0] * 9
permission = -1
ACTIVE_COLOR = "red"
LOCKED_COLOR = "lightgreen"
DEFAULT_COLOR = "white"


def reset_game():
    global current_player, permission, framesWin, buttons, fremesFall
    current_player = "X"
    framesWin = [''] * 9
    fremesFall = [0] * 9
    permission = -1
    # Очищаем все кнопки, возвращая им стандартный цвет и убирая текст
    for button in buttons:
        button.config(text="", bg=ACTIVE_COLOR)

def check_winner():
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Горизонтальные линии
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Вертикальные линии
        [0, 4, 8], [2, 4, 6]  # Диагональные линии
    ]
    for combo in winning_combinations:
        a, b, c = combo
        if framesWin[a] == framesWin[b]== framesWin[c] != "":
            return True
    return False

def check_miniwinner(fr):
    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Горизонтальные линии
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Вертикальные линии
        [0, 4, 8], [2, 4, 6]              # Диагональные линии
    ]
    for combo in winning_combinations:
        a, b, c = combo
        if fr[a]["text"] == fr[b]["text"] == fr[c]["text"] != "":
            fr[a].config(bg=LOCKED_COLOR)
            fr[b].config(bg=LOCKED_COLOR)
            fr[c].config(bg=LOCKED_COLOR)
            return True
    return False

def check_draw():
    return sum(fremesFall) == 81

def can_click(target, current_board, idx):
    global permission, current_player
    if fremesFall[target] == 9 or (fremesFall[current_board] == 8 and target == current_board):
        permission = -1
        for i in range(len(buttons)):
            if buttons[i]["bg"] != LOCKED_COLOR:
                if buttons[i]['text'] == '' and i != idx:
                    buttons[i].config(bg=ACTIVE_COLOR)
                else:
                    buttons[i].config(bg=DEFAULT_COLOR)
        return True
    elif permission == (current_board) or permission == -1:
        for i in range(len(buttons)):
            if buttons[i]["bg"] != LOCKED_COLOR:
                if (i >= target * 9) and (i < (target + 1) * 9) and buttons[i]['text'] == '' and i != idx:
                    buttons[i].config(bg=ACTIVE_COLOR)
                else:
                    buttons[i].config(bg=DEFAULT_COLOR)
        permission = target
        return True
    else:
        return False


def on_click(current_button):
    global current_player
    current_board = current_button // 9  # В каком мини поли проходит нынешнее нажатие кнопки
    next_board = current_button % 9
    if buttons[current_button]['text'] == "" and can_click(next_board, current_board, current_button):
        buttons[current_button]['text']  = current_player  # Записываем символ игрока (X или O)
        fremesFall[current_board] += 1
        if framesWin[current_board] == '' and check_miniwinner(buttons[current_board * 9:(current_board + 1) * 9]):  # Проверяем победу
            framesWin[current_board] = current_player

            if check_winner():
                messagebox.showinfo("WIN!", f"WIN {current_player}!")  # Всплывающее окно с победителем
                reset_game()
        if check_draw():
            messagebox.showinfo("DRAW!", f"DRAW!!!!")  # Всплывающее окно с победителем
            reset_game()
        # Меняем игрока
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

for i in range(9):
    # Frame = большой квадрат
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
    # 9 маленьких кнопок внутр квадрата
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
        buttons.append(button)  # Добавляем кнопку в список


reset_button = tk.Button(
    root,
    text="Новая игра",
    font=("Helvetica", 12, "bold"),
    bg="blue",
    fg="white",
    activeforeground="white",
    bd=0,
    relief="flat",
    pady=8,
    command=reset_game
)

reset_button.grid(row=3, column=0, columnspan=3, sticky="we")
# Запуск главного цикла программы
root.mainloop()