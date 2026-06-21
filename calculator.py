import tkinter as tk
import math

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("500x650")
root.resizable(False, False)

expression = ""

# Display
display = tk.Entry(
    root,
    font=("Arial", 24),
    justify="right",
    bd=10
)
display.pack(fill="both", padx=10, pady=10, ipady=10)

# Functions
def press(value):
    global expression

    if value == "^":
        expression += "**"
    else:
        expression += str(value)

    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)

def backspace():
    global expression
    expression = expression[:-1]
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def calculate():
    global expression

    try:
        result = eval(
            expression,
            {"__builtins__": None},
            {
                "sin": lambda x: math.sin(math.radians(x)),
                "cos": lambda x: math.cos(math.radians(x)),
                "tan": lambda x: math.tan(math.radians(x)),
                "sqrt": math.sqrt,
                "log": math.log10,
                "ln": math.log,
                "pi": math.pi,
                "e": math.e,
                "abs": abs,
                "pow": pow
            }
        )

        expression = str(result)

        display.delete(0, tk.END)
        display.insert(tk.END, expression)

    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        expression = ""

# Button Frame
button_frame = tk.Frame(root)
button_frame.pack(expand=True, fill="both")

buttons = [
    ["sin(", "cos(", "tan(", "sqrt("],
    ["log(", "ln(", "pi", "e"],
    ["(", ")", "^", "%"],
    ["C", "⌫", "/", "*"],
    ["7", "8", "9", "-"],
    ["4", "5", "6", "+"],
    ["1", "2", "3", "="],
    ["0", ".", "00"]
]

for row in buttons:
    row_frame = tk.Frame(button_frame)
    row_frame.pack(expand=True, fill="both")

    for btn in row:

        if btn == "C":
            command = clear
        elif btn == "⌫":
            command = backspace
        elif btn == "=":
            command = calculate
        else:
            command = lambda x=btn: press(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 16),
            command=command,
            relief="raised",
            bd=3
        ).pack(
            side="left",
            expand=True,
            fill="both",
            padx=2,
            pady=2
        )

root.mainloop()