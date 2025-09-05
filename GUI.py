from tkinter import *

def buttonclick(number):
    global operater
    operater = operater + str(number)
    input_value.set(operater)

def buttonclear():
    global operater
    operater = ""
    input_value.set("")

def buttonequal():
    global operater
    result = str(eval(operater))
    input_value.set(result)
    operater = ""



main = Tk()
main.title("calculter") 

operater = ""
input_value = StringVar()
display_text = Entry(main, font=("arial",20,"bold"),textvariable=input_value,bd=30,insertwidth=4,
                     bg="powder blue",justify=RIGHT)
display_text.grid(columnspan=4)



# row 1 :-- 7 8 9 +

btn_7 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="7",command=lambda: buttonclick(7))
btn_7.grid(row=1,column=0)

btn_8 = Button(main, padx=16,bd=8,fg="black", font=("arial",20,"bold"),text="8",command=lambda: buttonclick(8))
btn_8.grid(row=1,column=1)

btn_9 = Button(main, padx=16,bd=8,fg="black", font=("arial",20,"bold"),text="9",command=lambda: buttonclick(9))
btn_9.grid(row=1,column=2)

btn_add = Button(main,padx=16,bd=8,fg="green", font=("arial",20,"bold"),text="+",command=lambda: buttonclick("+"))
btn_add.grid(row=1,column=3)

# row 2:-- 4 5 6 -
btn_4 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="4",command=lambda: buttonclick(4))
btn_4.grid(row=2,column=0)

btn_5 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="5",command=lambda: buttonclick(5))
btn_5.grid(row=2,column=1)

btn_6 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="6",command=lambda: buttonclick(6))
btn_6.grid(row=2,column=2)

btn_sub = Button(main,padx=16,bd=8,fg="green",font=("arial",20,"bold"),text="-",command=lambda: buttonclick("-"))
btn_sub.grid(row=2,column=3)


# row 3:-- 1 2 3 *

btn_1 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="1",command=lambda: buttonclick(1))
btn_1.grid(row=3,column=0)

btn_2 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="2",command=lambda: buttonclick(2))
btn_2.grid(row=3,column=1)

btn_3 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="3",command=lambda: buttonclick(3))
btn_3.grid(row=3,column=2)

btn_mul = Button(main,padx=16,bd=8,fg="green",font=("arial",20,"bold"),text="*",command=lambda: buttonclick("*"))
btn_mul.grid(row=3,column=3)


# row 4 :-- 0 C = / 

btn_0 = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="0",command=lambda: buttonclick(0))
btn_0.grid(row=4,column=0)

btn_C = Button(main,padx=16,bd=8,fg="black",font=("arial",20,"bold"),text="C",command=buttonclear)
btn_C.grid(row=4,column=1)

btn_equ = Button(main,padx=16,bd=8,fg="blue",font=("arial",20,"bold"),text="=",command=buttonequal)
btn_equ.grid(row=4,column=2)

btn_div = Button(main,padx=16,bd=8,fg="green",font=("arial",20,"bold"),text="/",command=lambda: buttonclick("/"))
btn_div.grid(row=4,column=3)

main.mainloop()