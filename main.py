from tkinter import *

def check_null():
    global win
    is_an_input_empty = False

    for rows in buttons:
        for col in rows:
            current_btn = col
            if current_btn['text'] == '':
                is_an_input_empty = True

    if is_an_input_empty == False and win == False:
        print('Le jeu est nul.')

def check_win(clicked_row, clicked_col):
    count = 0

    for i in range(3):
        current_button = buttons[clicked_row][i]

        if current_button['text'] == current_player:
            count += 1

    if count == 3:
        print('win horizontale')
        print_winner()

    # detecter la victoire verticale
    count = 0
    for i in range(3):
        current_button = buttons[i][clicked_col]

        if current_button['text'] == current_player:
            count += 1

    if count == 3:
        print('win vertical')
        print_winner()

    # detecter la victoire diagonale
    count = 0
    for i in range(3):
        current_button = buttons[i][i]

        if current_button['text'] == current_player:
            count += 1

    if count == 3:
        print('win diagonale')
        print_winner()

    # detecter la victoire diagonale inversée
    count = 0
    for i in range(3):
        current_button = buttons[2-i][i]

        if current_button['text'] == current_player:
            count += 1

    if count == 3:
        print('win diagonale inverse')
        print_winner()

def place_symbol(row, column):
    clicked_button = buttons[row][column]
    if (clicked_button['text'] == ""):
        clicked_button.config(text=current_player)
        check_win(row, column)
        check_null()
        switch_player()

def draw_grid():
    for row in range(3):
        buttons_in_row = []

        for column in range(3):
            button = Button(
                root,
                font=("Arial", 30),
                width=7,
                height=3,
                command=lambda r=row, c=column: place_symbol(r, c)
            )
            button.grid(row=row, column=column)
            buttons_in_row.append(button)

        buttons.append(buttons_in_row)

def switch_player():
    global current_player

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

def print_winner():
    global current_player
    global win
    win = True
    print(f"le joueur {current_player} a gagné le jeu")

buttons = []
current_player = "X"
win = False

root = Tk()

draw_grid()
check_null()

root.minsize(500, 500)
root.title("TicTacToe")
root.mainloop()