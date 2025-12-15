from tkinter import *

windows = Tk()
windows.title("Print your name")
windows.geometry('500x300')

label1=Label(windows, text='Enter your name: ', fg = 'blue', font =('Arial', 14))
label1.grid(row=0,column=0,padx=5,pady=10)

data= StringVar()
textbox1 = Entry(windows, textvariable=data, fg = 'blue', font =('Arial', 14))
textbox1.grid(row=0,column=1)

def myfunction():
    emptylabel.config(text='You entered: '+data.get())

button1=Button(windows, command=myfunction,text='Save',fg = 'blue', font =('Arial', 14))
button1.grid(row=1,column=1, sticky= W)

emptylabel=Label(windows,fg = 'green', font =('Arial', 14))
emptylabel.grid(row=2,column=1, sticky=W,pady=10)
windows.mainloop()