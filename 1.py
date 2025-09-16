import tkinter as tk

def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        operation = operator.get()

        if operation == "+":
            result.set(num1 + num2)
        elif operation == "-":
            result.set(num1 - num2)
        elif operation == "*":
            result.set(num1 * num2)
        elif operation == "/":
            if num2 != 0:
                result.set(num1 / num2)
            else:
                result.set("Error (÷0)")
        else:
            result.set("Invalid")
    except ValueError:
        result.set("Error")

# main window
root = tk.Tk()
root.title("Simple Calculator")
root.geometry("300x250")

# inputs
tk.Label(root, text="Enter first number:").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter second number:").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

# operator dropdown
tk.Label(root, text="Choose operation:").pack(pady=5)
operator = tk.StringVar(root)
operator.set("+")  # default value
operations = tk.OptionMenu(root, operator, "+", "-", "*", "/")
operations.pack()

# calculate button
tk.Button(root, text="Calculate", command=calculate).pack(pady=10)

# result display
result = tk.StringVar()
tk.Label(root, textvariable=result, font=("Arial", 14)).pack(pady=10)

root.mainloop()