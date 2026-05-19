import customtkinter as ctk
from calculator import add, subtract, multiply, divide

# globals
display = ""
first_number = None
operator = ""

# logic
def number_click(number):
    global display
    display += str(number)
    result_label.configure(text=display)

def operator_click(op):
    global display, first_number, operator
    if display == "":
        return
    first_number = float(display)
    operator = op
    display = ""
    result_label.configure(text="")

def calculate():
    global display, first_number, operator
    if first_number is None or display == "" or operator == "":
        return
    second_number = float(display)
    if operator == "+":
        result = add(first_number, second_number)
    elif operator == "-":
        result = subtract(first_number, second_number)
    elif operator == "×":
        result = multiply(first_number, second_number)
    elif operator == "÷":
        result = divide(first_number, second_number)
    result = int(result) if result == int(result) else result
    result_label.configure(text=result)
    display = str(result)
    first_number = None
    operator = ""

def clear():
    global display, first_number, operator
    display = ""
    first_number = None
    operator = ""
    result_label.configure(text="")


# tkinter
root = ctk.CTk()
root.geometry("400x390")
root.resizable(False, False)
root.title("Simple Calculator")

# configure preset columns
root.columnconfigure((0, 1, 2, 3), weight=1)

# labels
label         = ctk.CTkLabel(root, text="Simple Calculator", font=("Arial", 18, "bold"))

# results usesa different ctkframe
result_frame = ctk.CTkFrame(root, fg_color="#1a1a1a", corner_radius=8)
result_label = ctk.CTkLabel(result_frame, text="0", font=("Arial", 28, "bold"), anchor="e")

# buttons
exit_button      = ctk.CTkButton(root, text="Exit", width=80, fg_color="#BC8034", command=root.destroy)
clear_button     = ctk.CTkButton(root, text="Clear", width=80, fg_color="#BC8034", command=clear)
calculate_button = ctk.CTkButton(root, text="=", height=60, fg_color="#BC8034", command=calculate)

# number buttons
number_one   = ctk.CTkButton(root, text="1", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(1))
number_two   = ctk.CTkButton(root, text="2", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(2))
number_three = ctk.CTkButton(root, text="3", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(3))
number_four  = ctk.CTkButton(root, text="4", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(4))
number_five  = ctk.CTkButton(root, text="5", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(5))
number_six   = ctk.CTkButton(root, text="6", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(6))
number_seven = ctk.CTkButton(root, text="7", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(7))
number_eight = ctk.CTkButton(root, text="8", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(8))
number_nine  = ctk.CTkButton(root, text="9", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(9))
number_zero  = ctk.CTkButton(root, text="0", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click(0))
decimal_button = ctk.CTkButton(root, text=".", height=60, fg_color="#D9CAB3", text_color="black", command=lambda: number_click("."))

# function buttons
divide_button   = ctk.CTkButton(root, text="÷", height=60, fg_color="#978D7D", command=lambda: operator_click("÷"))
multiply_button = ctk.CTkButton(root, text="×", height=60, fg_color="#978D7D", command=lambda: operator_click("×"))
subtract_button = ctk.CTkButton(root, text="-", height=60, fg_color="#978D7D", command=lambda: operator_click("-"))
add_button      = ctk.CTkButton(root, text="+", height=60, fg_color="#978D7D", command=lambda: operator_click("+"))

# number/operators/etc grid
# Title and buttons l/r
clear_button.grid(row=0, column=0, padx=4, pady=4, sticky="ew")
label.grid(row=0, column=1, columnspan=2, sticky="ew")
exit_button.grid(row=0, column=3, padx=4, pady=4, sticky="ew")

# result frame
result_frame.grid(row=1, column=0, columnspan=4, padx=10, pady=10, sticky="ew")
result_label.pack(fill="x", padx=10, pady=15)

# Rows below the result frame
# row 1
number_seven.grid(row=2, column=0, padx=4, pady=4, sticky="ew")
number_eight.grid(row=2, column=1, padx=4, pady=4, sticky="ew")
number_nine.grid(row=2, column=2, padx=4, pady=4, sticky="ew")
divide_button.grid(row=2, column=3, padx=4, pady=4, sticky="ew")

# row 2
number_four.grid(row=3, column=0, padx=4, pady=4, sticky="ew")
number_five.grid(row=3, column=1, padx=4, pady=4, sticky="ew")
number_six.grid(row=3, column=2, padx=4, pady=4, sticky="ew")
multiply_button.grid(row=3, column=3, padx=4, pady=4, sticky="ew")

# row 3
number_one.grid(row=4, column=0, padx=4, pady=4, sticky="ew")
number_two.grid(row=4, column=1, padx=4, pady=4, sticky="ew")
number_three.grid(row=4, column=2, padx=4, pady=4, sticky="ew")
subtract_button.grid(row=4, column=3, padx=4, pady=4, sticky="ew")

# row 4
number_zero.grid(row=5, column=0, padx=4, pady=4, sticky="ew")
decimal_button.grid(row=5, column=1, padx=4, pady=4, sticky="ew")
calculate_button.grid(row=5, column=2, padx=4, pady=4, sticky="ew")
add_button.grid(row=5, column=3, padx=4, pady=4, sticky="ew")

root.mainloop()
