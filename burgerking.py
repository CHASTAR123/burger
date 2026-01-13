from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox

screen = Tk()
screen.title('Burger King')
screen.geometry('600x800')
screen.config(background='cyan')

Label(
    screen,text='Welcome to Burger King',font=('arial', 15, 'bold'),background='cyan',border=20,relief='sunken').grid(pady=20, row=0, column=1)

Label(screen, text='Select your Burger').grid(row=2, column=0, padx= 25, pady = 20)
Label(screen, text='Select the Toppings').grid(row=2, column=1, padx= 25, pady = 20)
Label(screen, text='Select the Burger Size').grid(row=2, column=2, padx= 25, pady = 20)

burger_var = StringVar()
burger_options = Combobox(screen,textvariable=burger_var,values=["Whopper","Cheese burger","Chicken burger","Veg burger","Zinger burger"])
burger_options.grid(row=3, column=1, padx= 25, pady = 20)
burger_options.set("Select Burger")

topping_var = StringVar()
burger_topping = Combobox(screen,textvariable=topping_var,values=["Cheese","Lettuce","Tomato","Onion","Pickles", "Extra Cheexe"])
burger_topping.grid(row=3, column= 0, padx= 25, pady = 20)
burger_topping.set("Select Topping")

size_var = StringVar()
burger_size = Combobox(screen,textvariable=size_var,values=["Small", "Medium", "Large"])
burger_size.grid(row=3, column=2, padx= 25, pady = 20)
burger_size.set("Select Size")

Checkbutton(screen,text = 'cheese' ).grid()
Radiobutton(screen , text= 'small')
screen.mainloop()
