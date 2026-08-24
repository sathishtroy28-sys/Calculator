from tkinter import Button, Tk, StringVar, Entry
class calculator:
    def __init__(self, master):
        master.title("Calculator")
        master.geometry("360x425")
        master.config(bg="grey")
        master.resizable(False, False)

        self.equation = StringVar()
        self.entry_value = ''
        Entry(width=22,bg='white',font=('arial',20,'bold'),justify='right',textvariable=self.equation).place(x=10,y=10)

        Button(width=11,height=4,text='AC',font=('arial',9,'bold'),relief='flat',bg='white',command = self.clear).place(x=0,y=50)
        Button(width=11,height=4,text='⌫',font=('arial',9,'bold'),relief='flat',bg='white',command = self.backspace).place(x=90,y=50)
        Button(width=11,height=4,text='%',font=('arial',9,'bold'),relief='flat',bg='white',command = self.percentage).place(x=180,y=50)
        Button(width=11,height=4,text='/',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show('/')).place(x=270,y=50)
        Button(width=11,height=4,text='7',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(7)).place(x=0,y=125)
        Button(width=11,height=4,text='8',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(8)).place(x=90,y=125)
        Button(width=11,height=4,text='9',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(9)).place(x=180,y=125)
        Button(width=11,height=4,text='*',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show('*')).place(x=270,y=125)
        Button(width=11,height=4,text='4',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(4)).place(x=0,y=200)
        Button(width=11,height=4,text='5',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(5)).place(x=90,y=200)
        Button(width=11,height=4,text='6',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(6)).place(x=180,y=200)
        Button(width=11,height=4,text='+',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show('+')).place(x=270,y=200)
        Button(width=11,height=4,text='1',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(1)).place(x=0,y=275)
        Button(width=11,height=4,text='2',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(2)).place(x=90,y=275)
        Button(width=11,height=4,text='3',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(3)).place(x=180,y=275)
        Button(width=11,height=4,text='-',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show('-')).place(x=270,y=275)
        Button(width=11,height=4,text='00',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show('00')).place(x=0,y=350)
        Button(width=11,height=4,text='0',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show(0)).place(x=90,y=350)
        Button(width=11,height=4,text='.',font=('arial',9,'bold'),relief='flat',bg='white',command = lambda:self.show('.')).place(x=180,y=350)
        Button(width=11,height=4,text='=',font=('arial',9,'bold'),relief='flat',bg='green',command = lambda:self.solve()).place(x=270,y=350)

    def show(self, value):
        self.entry_value += str(value)
        self.equation.set(self.entry_value)

    def clear(self):
        self.entry_value = ''
        self.equation.set(self.entry_value)

    def solve(self):
        try:
            self.entry_value = str(eval(self.entry_value))
            self.equation.set(self.entry_value)
        except (SyntaxError, ZeroDivisionError):
            self.equation.set("Error")
            self.entry_value = ""


    def backspace(self):
        self.entry_value = self.entry_value[:-1]
        self.equation.set(self.entry_value)

    def percentage(self):
        try:
            self.entry_value = str(eval(self.entry_value)/100)
            self.equation.set(self.entry_value)
        except (SyntaxError, ZeroDivisionError):
            self.equation.set("Error")
            self.entry_value = ""


root = Tk()
calc = calculator(root)
root.mainloop()