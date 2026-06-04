import tkinter as tk
from tkinter import messagebox

# Window setup
root = tk.Tk()
root.title("SUPER TicTacToe")
icon_image = tk.PhotoImage(file="XOicon.png")
root.iconphoto(False, icon_image)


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
    command=StrictMode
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