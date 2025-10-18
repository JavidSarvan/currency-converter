from tkinter import*
import tkinter.font as font

my_window = Tk()
my_window.title("dollars to pounds converter")

description = Label(text = 'Dollars -> Pounds',font=font.Font(size=20), fg= "grey")
description.pack()

frame = Frame(my_window)
frame.pack(pady = 20)

message_one = Label(frame,text='Enter Currency In Dollars', font=font.Font(size = 20),fg = "grey")
message_one.grid(row = 0, column=0)

dollar_value= Entry(frame)
dollar_value.grid(row = 0, column = 1)

error_msg=Label(frame, text= 'Please enter valid input', font=font.Font(size=8), fg = 'red')

output_pounds= Label(frame,font=font.Font)

mainloop()