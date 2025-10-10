from tkinter import *

root = Tk()
root.title("Unit Converter")
root.geometry("200x250")

value = ""

def press(num):
    global value
    value = value + num
    entry.delete(0, END)
    entry.insert(0, value)

def convert():
    global value
    try:
        num = float(value)
        from_unit = from_choice.get()
        to_unit = to_choice.get()
        
        to_meters = {
            "meter": 1,
            "kilometer": 1000,
            "centimeter": 0.01,
            "millimeter": 0.001
        }
        
        in_meters = num * to_meters[from_unit]
        result = in_meters / to_meters[to_unit]
        
        result_label.config(text=f"{result} {to_unit}")
        value = ""
    except:
        result_label.config(text="Error")

def clear():
    global value
    value = ""
    entry.delete(0, END)
    entry.insert(0, "0")
    result_label.config(text="Result will show here")

entry = Entry(root, width=25)
entry.grid(row=0, column=0, columnspan=3, padx=5, pady=5)
entry.insert(0, "0")

result_label = Label(root, text="Result will show here")
result_label.grid(row=1, column=0, columnspan=3, pady=5)

from_label = Label(root, text="From:")
from_label.grid(row=2, column=0)

from_choice = StringVar(root)
from_choice.set("meter")  
from_menu = OptionMenu(root, from_choice, "meter", "kilometer", "centimeter", "millimeter")
from_menu.grid(row=2, column=1, columnspan=2)

to_label = Label(root, text="To:")
to_label.grid(row=3, column=0)

to_choice = StringVar(root)
to_choice.set("kilometer") 
to_menu = OptionMenu(root, to_choice, "meter", "kilometer", "centimeter", "millimeter")
to_menu.grid(row=3, column=1, columnspan=2)

b1 = Button(root, text="1", width=6, command=lambda: press("1"))
b1.grid(row=4, column=0)

b2 = Button(root, text="2", width=6, command=lambda: press("2"))
b2.grid(row=4, column=1)

b3 = Button(root, text="3", width=6, command=lambda: press("3"))
b3.grid(row=4, column=2)

b4 = Button(root, text="4", width=6, command=lambda: press("4"))
b4.grid(row=5, column=0)

b5 = Button(root, text="5", width=6, command=lambda: press("5"))
b5.grid(row=5, column=1)

b6 = Button(root, text="6", width=6, command=lambda: press("6"))
b6.grid(row=5, column=2)

b7 = Button(root, text="7", width=6, command=lambda: press("7"))
b7.grid(row=6, column=0)

b8 = Button(root, text="8", width=6, command=lambda: press("8"))
b8.grid(row=6, column=1)

b9 = Button(root, text="9", width=6, command=lambda: press("9"))
b9.grid(row=6, column=2)

b0 = Button(root, text="0", width=6, command=lambda: press("0"))
b0.grid(row=7, column=0)

b_dot = Button(root, text=".", width=6, command=lambda: press("."))
b_dot.grid(row=7, column=1)

convert_button = Button(root, text="Convert", command=convert)
convert_button.grid(row=7, column=2)

clear_button = Button(root, text="Clear", width= 22, command=clear)
clear_button.grid(row=8, column=0, columnspan=3)

root.mainloop()