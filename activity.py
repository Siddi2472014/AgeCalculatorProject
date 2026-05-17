from tkinter import *
from datetime import datetime
window=Tk()
window.geometry("400x400")
window.title("Age Calculator App")
f2 = Frame(master=window, bg="yellow", height=200, width=300)
f2.pack()
l1=Label(text="Please enter your birthday in the format, 'dd/mm/yyyy':")
l1.place(x=50, y=0)
Ent1=Entry()
Ent1.place(x=50,y=30)
l2 = Label(text="")
l2.place(x=50, y=120)
def calculate_age():
    global user_birthday
    user_birthday = Ent1.get()
    birth_date = datetime.strptime(user_birthday, "%d/%m/%Y")
    today = datetime.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1
    l2.config(text=f"Hello, you are {age} years old, how do you do?")
btn = Button(text="Calculate Age", command=calculate_age)
btn.place(x=50, y=70)
window.mainloop()