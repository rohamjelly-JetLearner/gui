from tkinter import *

root=Tk()

root.geometry('200x200')

button=Button(root,text='close window or you die',bg='blue',command=root.destroy)
button.pack(side='top')
root.mainloop()

