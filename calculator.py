import tkinter as tk
from tkinter import messagebox

# --- Main Window ---
root = tk.Tk()
root.title("Simple Calculator")

# Wider and taller so every button is visible
root.geometry("450x600")
root.resizable(False, False)     # prevent accidental shrink

expression = ""

def press(num):
    """Append a number or operator to the expression."""
    global expression
    expression += str(num)
    equation.set(expression)

def equalpress():
    """Evaluate the expression and display result."""
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero")
        equation.set("")
        expression = ""
    except:
        messagebox.showerror("Error", "Invalid Input")
        equation.set("")
        expression = ""

def clear():
    """Clear the display."""
    global expression
    expression = ""
    equation.set("")

equation = tk.StringVar()

# --- Display Entry ---
entry = tk.Entry(
    root,
    textvariable=equation,
    font=('Arial', 28),
    bd=12,
    relief=tk.RIDGE,
    justify="right"
)
entry.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=20, pady=20, padx=10)

# --- Buttons Layout ---
# Each tuple: (text, row, column)
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3),
    ('C',5,0)
]

for (text, r, c) in buttons:
    if text == '=':
        cmd = equalpress
    elif text == 'C':
        cmd = clear
    else:
        cmd = lambda x=text: press(x)

    tk.Button(
        root,
        text=text,
        width=6,
        height=2,
        font=('Arial', 24),
        command=cmd
    ).grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

# Make all columns expand evenly inside the fixed width
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
