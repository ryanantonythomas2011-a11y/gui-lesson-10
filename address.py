from tkinter import*
from tkinter import messagebox
from tkinter.filedialog import*

screen = Tk()
screen.geometry("600x700")


title_label = Label(screen,text="My Address Book")
title_label.place(x=50,y=50)
myaddressbook = {}

name_label = Label(screen,text="Name: ")
name_label.place(x=200,y=100)
name_entry = Entry(screen,width=8)
name_entry.place(x=300,y=100)

address_label = Label(screen,text="Address: ")
address_label.place(x=200,y=150)
address_entry = Entry(screen,width=8)
address_entry.place(x=300,y=150)

mobile_label = Label(screen,text="Phone Number: ")
mobile_label.place(x=200,y=200)
mobile_entry = Entry(screen,width=8)
mobile_entry.place(x=300,y=200)

Email_label = Label(screen,text="Email: ")
Email_label.place(x=200,y=250)
Email_entry = Entry(screen,width=8)
Email_entry.place(x=300,y=250)

Birthday_label = Label(screen,text="Birthday: ")
Birthday_label.place(x=200,y=300)
Birthday_entry = Entry(screen,width=8)
Birthday_entry.place(x=300,y=300)


def clearall():
    name_entry.delete(0,END)
    address_entry.delete(0,END)
    mobile_entry.delete(0,END)
    Email_entry.delete(0,END)
    Birthday_entry.delete(0,END)
def edit():
    clearall()
    index = listbox.curselection()
    if index:
        name_entry.insert(0,listbox.get(index))
        details = myaddressbook[name_entry.get()]
        address_entry.insert(0,details[0])
        mobile_entry.insert(0,details[1])
        Email_entry.insert(0,details[2])
        Birthday_entry.insert(0,details[3])
    else:
        messagebox.showerror("Error","select a name")
def info(event):
    newscreen = Toplevel(screen)
    index = listbox.curselection()
    contact = ""
    if index:
        key = listbox.get(index)
        contact = "Name: " + key + "\n"
        details = myaddressbook[key]
        contact += "adress: " + details[0] + "\n"
        contact += "mobile: " + details[1] +"\n"
        contact += "E-mail: " + details[2] + "\n"
        contact += "Birthday: " + details[3] + "\n"
    l = Label(newscreen)
    l.configure(text= contact)
    l.place(x=10,y=10)
listbox = Listbox(screen,width=20,height=15)
listbox.place(x=50,y=100)
listbox.bind("<<ListboxSelect>>",info)
def delete():
    index = listbox.curselection()
    if index:
        del myaddressbook[listbox.get(index)]
        listbox.delete(index)
        clearall()
    else:
        messagebox.showerror("Error","Select a name")
def reset():
    clearall()
    listbox.delete(0,END)
    myaddressbook.clear()
    title_label.configure(text="My adress Book")
def open():
    global myaddressbook
    reset()
    f = askopenfile(title="Open File")
    if f :
        myaddressbook = eval(f.read())
        for i in myaddressbook.keys():
            listbox.insert(END,i)
    else:
        messagebox.showwarning("Warning","No address book opened")
def save():
    f = asksaveasfile(defaultextension=".txt")
    if f:
        print(myaddressbook,file=f)
        reset()
    else:
        messagebox.showwarning("Warning","Address book not saved")

def update():
    key = name_entry.get()
    if key == "":
        messagebox.showerror("Error","Name must be entered")
    else:
        if key not in myaddressbook.keys():
            listbox.insert(END,key)
        myaddressbook[key] = (address_entry.get(),mobile_entry.get(),Email_entry.get(),Birthday_entry.get())
        clearall()

open_button = Button(screen,text="Open",command=open)
open_button.place(x=200,y=50)

edit_button = Button(screen,text="Edit",command=edit)
edit_button.place(x=50,y=350)

delete_button = Button(screen,text="Delete",command=delete)
delete_button.place(x=120,y=350)

update_button = Button(screen,text="Update/Add",command=update)
update_button.place(x=300,y=350)

save_button = Button(screen,text="Save",width=10,command=save)
save_button.place(x=300,y=400)

mainloop()
