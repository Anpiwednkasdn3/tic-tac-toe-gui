import tkinter as tk

window = tk.Tk()

window.title("Tic Tac Toe")

window.geometry("400x400")

row_1 = ["_", "_", "_"] 
row_2 = ["_", "_", "_"] 
row_3 = ["_", "_", "_"]

place_1 = "".join(row_1[0])
place_2 = "".join(row_1[1])
place_3 = "".join(row_1[2])
place_4 = "".join(row_1[0])
place_5 = "".join(row_1[1])
place_6 = "".join(row_1[2])
place_7 = "".join(row_1[0])
place_8 = "".join(row_1[1])
place_9 = "".join(row_1[2])

counter = 0
turn = counter % 2

win = False

def turn_decider():
    global counter
    global turn
    counter += 1
    turn = counter % 2

turn_shown = tk.Label(window, text = "X's turn")
turn_shown.place(x = 200, y = 50)

def turn_show():
    global turn_text
    if turn == 0:
        turn_shown.config(text = "X's turn")

    if turn == 1:
        turn_shown.config(text = "O's turn")

def X_wins():
    global win
    win = True
    turn_shown.config(text = "X wins")
    
def O_wins():
    global win
    win = True
    turn_shown.config(text = "O wins")
    
def check_if_win():
    if row_1[0] == "X" and row_1[1] == "X" and row_1[2] == "X":
        X_wins()
        
    elif row_2[0] == "X" and row_2[1] == "X" and row_2[2] == "X":
        X_wins()
        
    elif row_3[0] == "X" and row_3[1] == "X" and row_3[2] == "X":
        X_wins()
        
    elif row_1[0] == "X" and row_2[0] == "X" and row_3[0] == "X":
        X_wins()
        
    elif row_1[1] == "X" and row_2[1] == "X" and row_3[1] == "X":
        X_wins()
        
    elif row_1[2] == "X" and row_2[2] == "X" and row_3[2] == "X":
        X_wins()
        
    elif row_1[0] == "X" and row_2[1] == "X" and row_3[2] == "X":
        X_wins()
        
    elif row_1[2] == "X" and row_2[1] == "X" and row_3[0] == "X":
        X_wins()

    elif row_1[0] == "O" and row_1[1] == "O" and row_1[2] == "O":
        O_wins()
        
    elif row_2[0] == "O" and row_2[1] == "O" and row_2[2] == "O":
        O_wins()
        
    elif row_3[0] == "O" and row_3[1] == "O" and row_3[2] == "O":
        O_wins()
        
    elif row_1[0] == "O" and row_2[0] == "O" and row_3[0] == "O":
        O_wins()
        
    elif row_1[1] == "O" and row_2[1] == "O" and row_3[1] == "O":
        O_wins()
        
    elif row_1[2] == "O" and row_2[2] == "O" and row_3[2] == "O":
        O_wins()
        
    elif row_1[0] == "O" and row_2[1] == "O" and row_3[2] == "O":
        O_wins()
        
    elif row_1[2] == "O" and row_2[1] == "O" and row_3[0] == "O":
        O_wins()
        
    elif "_" not in row_1 and "_" not in row_2 and "_" not in row_3 and win == False:
        turn_shown.config(text = "Tie")
        
def button_1_pressed():
    global row_1
    if row_1[0] == "_":
        turn_decider()
        if turn == 1:
            row_1[0] = "X"
            button_1.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_1[0] = "O"
            button_1.config(text = "O")
            turn_show()
            check_if_win()
            
def button_2_pressed():
    global row_1
    if row_1[1] == "_":
        turn_decider()
        if turn == 1:
            row_1[1] = "X"
            button_2.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_1[1] = "O"
            button_2.config(text = "O")
            turn_show()
            check_if_win()
            
def button_3_pressed():
    global row_1
    if row_1[2] == "_":
        turn_decider()
        if turn == 1:
            row_1[2] = "X"
            button_3.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_1[2] = "O"
            button_3.config(text = "O")
            turn_show()
            check_if_win()
            
def button_4_pressed():
    global row_2
    if row_2[0] == "_":
        turn_decider()
        if turn == 1:
            row_2[0] = "X"
            button_4.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_2[0] = "O"
            button_4.config(text = "O")
            turn_show()
            check_if_win()
            
def button_5_pressed():
    global row_2
    if row_2[1] == "_":
        turn_decider()
        if turn == 1:
            row_2[1] = "X"
            button_5.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_2[1] = "O"
            button_5.config(text = "O")
            turn_show()
            check_if_win()
            
def button_6_pressed():
    global row_2
    if row_2[2] == "_":
        turn_decider()
        if turn == 1:
            row_2[2] = "X"
            button_6.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_2[2] = "O"
            button_6.config(text = "O")
            turn_show()
            check_if_win()
            
def button_7_pressed():
    global row_3
    if row_3[0] == "_":
        turn_decider()
        if turn == 1:
            row_3[0] = "X"
            button_7.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_3[0] = "O"
            button_7.config(text = "O")
            turn_show()
            check_if_win()

def button_8_pressed():
    global row_3
    if row_3[1] == "_":
        turn_decider()
        if turn == 1:
            row_3[1] = "X"
            button_8.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_3[1] = "O"
            button_8.config(text = "O")
            turn_show()
            check_if_win()
            
def button_9_pressed():
    global row_3
    if row_3[2] == "_":
        turn_decider()
        if turn == 1:
            row_3[2] = "X"
            button_9.config(text = "X")
            turn_show()
            check_if_win()
            
        if turn == 0:
            row_3[2] = "O"
            button_9.config(text = "O")
            turn_show()
            check_if_win()
            
button_1 = tk.Button(window, text = place_1, font = ("Arial", 20), command = button_1_pressed)
button_2 = tk.Button(window, text = place_2, font = ("Arial", 20), command = button_2_pressed)
button_3 = tk.Button(window, text = place_3, font = ("Arial", 20), command = button_3_pressed)
button_4 = tk.Button(window, text = place_4, font = ("Arial", 20), command = button_4_pressed)
button_5 = tk.Button(window, text = place_5, font = ("Arial", 20), command = button_5_pressed)
button_6 = tk.Button(window, text = place_6, font = ("Arial", 20), command = button_6_pressed)
button_7 = tk.Button(window, text = place_7, font = ("Arial", 20), command = button_7_pressed)
button_8 = tk.Button(window, text = place_8, font = ("Arial", 20), command = button_8_pressed)
button_9 = tk.Button(window, text = place_9, font = ("Arial", 20), command = button_9_pressed)

button_1.place(x = 100 , y = 100)
button_2.place(x = 200 , y = 100)
button_3.place(x = 300 , y = 100)
button_4.place(x = 100 , y = 200)
button_5.place(x = 200 , y = 200)
button_6.place(x = 300 , y = 200)
button_7.place(x = 100 , y = 300)
button_8.place(x = 200 , y = 300)
button_9.place(x = 300 , y = 300)

window.mainloop()