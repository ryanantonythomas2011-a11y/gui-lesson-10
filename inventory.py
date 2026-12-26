
from tkinter import*
from tkinter import messagebox

screen = Tk()
screen.geometry("500x300")
screen.title("Smart Inventory Manager")

title_label = Label(screen,text="Smart Inventory Manager",font=("Arial",16,"bold"))
title_label.place(x=115,y=30)

myinventory = {}

name_label = Label(screen,text="Product Name:")
name_label.place(x=10,y=85)
name_entry = Entry(screen,width=20)
name_entry.place(x=110,y=80)

id_label = Label(screen,text="Product ID:")
id_label.place(x=10,y=115)
id_entry = Entry(screen,width=20)
id_entry.place(x=110,y=110)

price_label = Label(screen,text="Price ($):")
price_label.place(x=10,y=145)
price_entry = Entry(screen,width=20)
price_entry.place(x=110,y=140)

quantity_label = Label(screen,text="Quantity:")
quantity_label.place(x=10,y=175)
quantity_entry = Entry(screen,width=20)
quantity_entry.place(x=110,y=170)

listbox = Listbox(screen,width=25,height=10)
listbox.place(x=260,y=75)

def clearall():
    name_entry.delete(0,END)
    id_entry.delete(0,END)
    price_entry.delete(0,END)
    quantity_entry.delete(0,END)

def add():
    name = name_entry.get()
    productid = id_entry.get()
    price = price_entry.get()
    quantity = quantity_entry.get()

    if name == "" or productid == "" or price == "" or quantity == "":
        messagebox.showerror("Error","Fill in all the details")
    else:
        if productid in myinventory:
            messagebox.showerror("Error","Product ID already exists")
        else:
            myinventory[productid] = (name,price,quantity)
            listbox.insert(END,name + " - " + productid)
            clearall()

def delete():
    index = listbox.curselection()

    if index:
        product = listbox.get(index)
        productid = product.split(" - ")[1]

        del myinventory[productid]
        listbox.delete(index)
        clearall()
    else:
        messagebox.showerror("Error","Select an item")

add_button = Button(screen,text="Add Item",width=10,command=add)
add_button.place(x=15,y=215)

delete_button = Button(screen,text="Delete",width=10,command=delete)
delete_button.place(x=105,y=215)

clear_button = Button(screen,text="Clear",width=10,command=clearall)
clear_button.place(x=195,y=215)

mainloop()
