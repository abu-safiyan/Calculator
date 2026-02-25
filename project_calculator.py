import tkinter as tk
def button_press(text):
    global equation_text
    equation_text+=str(text)
    equation_label.set(equation_text)
def equals():
    global equation_text
    try:
        equation_text=str(eval(equation_label.get()))
        equation_label.set(equation_text)
    except SyntaxError:
        equation_text=''
        equation_label.set('Syntax Error')
    except ZeroDivisionError:
        equation_text=''
        equation_label.set('Math Error')
def clears():
    global equation_text
    equation_text=''
    equation_label.set(equation_text)
window=tk.Tk()
window.geometry('500x600')
equation_text=''
equation_label=tk.StringVar()
label=tk.Label(window, textvariable=equation_label,font=('consolas', 20), width=24, height=2, bg='white')
label.pack()
frame=tk.Frame(window)
frame.pack()
button1=tk.Button(frame, text='1', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(1))
button1.grid(row=0, column=0)
button2=tk.Button(frame, text='2', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(2),)
button2.grid(row=0, column=1)
button3=tk.Button(frame, text='3', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(3))
button3.grid(row=0, column=2)
button4=tk.Button(frame, text='4', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(4))
button4.grid(row=1, column=0)
button5=tk.Button(frame, text='5', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(5))
button5.grid(row=1, column=1)
button6=tk.Button(frame, text='6', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(6))
button6.grid(row=1, column=2)
button7=tk.Button(frame, text='7', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(7))
button7.grid(row=2, column=0)
button8=tk.Button(frame, text='8', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(8))
button8.grid(row=2, column=1)
button9=tk.Button(frame, text='9', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(9))
button9.grid(row=2, column=2)
button0=tk.Button(frame, text='0', font=('arial', 35), height=1, width=3,
    command=lambda:button_press(0))
button0.grid(row=3, column=0)
dot=tk.Button(frame, text='.', font=('arial', 35), height=1, width=3,
    command=lambda:button_press('.'))
dot.grid(row=3, column=1)
plus=tk.Button(frame, text='+', font=('arial', 35), height=1, width=3,
    command=lambda:button_press('+'))
plus.grid(row=0, column=3)
minus=tk.Button(frame, text='-', font=('arial', 35), height=1, width=3,
    command=lambda:button_press('-'))
minus.grid(row=1, column=3)
multiply=tk.Button(frame, text='x', font=('arial', 35), height=1, width=3,
    command=lambda:button_press('*'))
multiply.grid(row=2, column=3)
divide=tk.Button(frame, text='/', font=('arial', 35), height=1, width=3,
    command=lambda:button_press('/'))
divide.grid(row=3, column=3)
equal=tk.Button(frame, text='=', font=('arial', 35), height=1, width=3, command=equals)
equal.grid(row=3, column=2)
clear=tk.Button(frame, text='Clear', font=('arial', 35), height=1, width=6, command=clears)
clear.grid(row=4, column=1, columnspan=2)
window.mainloop()