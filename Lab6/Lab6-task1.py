from tkinter import *

root = Tk()
root.title("Simple Calculator")

expression = ""

def press(num):
    global expression
    expression = expression + num
    entry.delete(0, END)
    entry.insert(0, expression)

def calculate():
    global expression
    result = eval(expression)
    entry.delete(0, END)
    entry.insert(0, str(result))  
    expression = ""

def clear():
    global expression
    expression = ""
    entry.delete(0, END)
    entry.insert(0, "0")

entry = Entry(root, width=25)
entry.grid(row=0, columnspan=4)

b1 = Button(root, text="1", width= 6, command=lambda: press("1"))
b1.grid(row=1, column=0)

b2 = Button(root, text="2",width= 6, command=lambda: press("2"))
b2.grid(row=1, column=1)

b3 = Button(root, text="3", width= 6, command=lambda: press("3"))
b3.grid(row=1, column=2)

b4 = Button(root, text="4", width= 6, command=lambda: press("4"))
b4.grid(row=2, column=0)

b5 = Button(root, text="5", width= 6, command=lambda: press("5"))
b5.grid(row=2, column=1)

b6 = Button(root, text="6", width= 6, command=lambda: press("6"))
b6.grid(row=2, column=2)

b7 = Button(root, text="7", width= 6, command=lambda: press("7"))
b7.grid(row=3, column=0)

b8 = Button(root, text="8", width= 6, command=lambda: press("8"))
b8.grid(row=3, column=1)

b9 = Button(root, text="9",width= 6, command=lambda: press("9"))
b9.grid(row=3, column=2)


b_sub = Button(root, text="-", width= 6, command=lambda: press("-"))
b_sub.grid(row=4, column=0)


b0 = Button(root, text="0",width= 6, command=lambda: press("0"))
b0.grid(row=4, column=1)

b_dot = Button(root, text=".",width= 6, command=lambda: press("."))
b_dot.grid(row=4, column=2)

b_add = Button(root, text="+", width= 6, command=lambda: press("+"))
b_add.grid(row=5, column=0)

b_mul = Button(root, text="*", width= 6, command=lambda: press("*"))
b_mul.grid(row=5, column=1)

b_div = Button(root, text="/", width= 6, command=lambda: press("/"))
b_div.grid(row=5, column=2)

b_equal = Button(root, text="=", width= 6, command=calculate)
b_equal.grid(row=6, column=0)

b_clear = Button(root, text="C", command=clear, width=14)
b_clear.grid(row=6, column=1, columnspan=2)

root.mainloop()