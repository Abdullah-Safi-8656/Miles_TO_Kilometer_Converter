#Made by Abdullah Safi

from tkinter import *


def miles_to_kilometer():
  miles = float(miles_input.get())
  km = round (miles * 1.609)
  kilometer_result_lable.config(text=f'{km}')



window = Tk()
window.minsize(height=100, width=200)
window.config(padx=20, pady=20)
window.title("Miles to Kilometer Converter")

miles_input = Entry(width=10)
miles_input.grid(column=1, row=0)

miles_lable = Label(text='miles', fg='red')
miles_lable.grid(column=2, row=0)

isEqual_lable = Label(text='is equal to', fg='brown')
isEqual_lable.grid(column=0, row=1)


kilometer_result_lable = Label(text='0', fg='green')
kilometer_result_lable.grid(column=1, row=1)


kilometer_lable = Label(text='Km', fg='blue' )
kilometer_lable.grid(column=2, row=1)

button = Button(text='Calculate', bg='red', fg='white',command=miles_to_kilometer)
button.grid(column=1, row=2)


window.mainloop()