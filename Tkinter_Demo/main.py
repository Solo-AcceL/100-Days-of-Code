from tkinter import *

window = Tk()
window.title("GUI Demo")
window.config(padx=20, pady=20)

label1 = Label(text="Miles")
label1.grid(row=0, column=2)

label2 = Label(text="is equal to")
label2.grid(row=1, column=0)

label3 = Label(text="0")
label3.grid(row=1, column=1)

label4 = Label(text="Km")
label4.grid(row=1, column=2)


def button_click():
    miles = float(input.get())
    km_conversion = str(miles * 1.609)
    label3.config(text=km_conversion)


button = Button(text="Calculate", command=button_click)
button.grid(row=2, column=1)

input = Entry(width=12)
input.insert(END, "Enter a Value")
input.grid(row=0, column=1)

window.mainloop()