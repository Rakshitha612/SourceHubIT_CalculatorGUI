import tkinter as tk
from math import sqrt
from tkinter import messagebox

root = tk.Tk()
root.title("Advanced Calculator")
root.geometry("460x650")
root.resizable(False, False)

expression = ""
memory = 0.0   # memory storage

def press(char):
    """Add numbers/operators to the expression."""
    global expression
    expression += str(char)
    equation.set(expression)

def equalpress():
    """Evaluate the full expression."""
    global expression
    try:
        # Replace user-friendly symbols with Python operators
        exp = expression.replace("×", "*").replace("÷", "/").replace("%", "/100")
        result = str(eval(exp))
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
    global expression
    expression = ""
    equation.set("")

def sqrt_calc():
    global expression
    try:
        val = float(eval(expression))
        result = str(sqrt(val))
        equation.set(result)
        expression = result
    except:
        messagebox.showerror("Error", "Invalid Input for √")
        equation.set("")
        expression = ""

# --- Simple Memory Functions ---
def memory_add():
    global memory, expression
    try:
        memory += float(eval(expression))
    except:
        pass  # ignore if invalid

def memory_subtract():
    global memory, expression
    try:
        memory -= float(eval(expression))
    except:
        pass

def memory_recall():
    global memory, expression
    expression += str(memory)
    equation.set(expression)

def memory_clear():
    global memory
    memory = 0.0

equation = tk.StringVar()

# Display
entry = tk.Entry(
    root, textvariable=equation,
    font=('Arial', 28), bd=12,
    relief=tk.RIDGE, justify="right"
)
entry.grid(row=0, column=0, columnspan=5, ipadx=8, ipady=20, pady=20, padx=10)

# Button layout: (label, row, column, command)
buttons = [
    ("MC",1,0,memory_clear), ("MR",1,1,memory_recall),
    ("M+",1,2,memory_add),   ("M-",1,3,memory_subtract),
    ("C", 1,4, clear),

    ("7",2,0), ("8",2,1), ("9",2,2), ("÷",2,3),
    ("√",2,4, sqrt_calc),

    ("4",3,0), ("5",3,1), ("6",3,2), ("×",3,3),
    ("%",3,4),

    ("1",4,0), ("2",4,1), ("3",4,2), ("-",4,3),

    ("0",5,0), (".",5,1), ("=",5,2, equalpress), ("+",5,3)
]

for (label, r, c, *extra_cmd) in buttons:
    if extra_cmd:
        cmd = extra_cmd[0]
    elif label == "=":
        cmd = equalpress
    else:
        cmd = lambda x=label: press(x)

    tk.Button(
        root, text=label,
        width=6, height=2,
        font=('Arial', 22),
        command=cmd
    ).grid(row=r, column=c, padx=10, pady=10, sticky="nsew")

# Make all columns expand evenly
for i in range(5):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()
