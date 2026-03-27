#24331A05D4
#GUI using CheckButton and Radiobutton
from tkinter import *
root=Tk()
root.title("CheckButton and Radiobutton Example")
root.geometry("300x200")
var1=IntVar()
check=Checkbutton(root,text="I like Python",variable=var1)
check.pack()
gender=StringVar()
r1=Radiobutton(root,text="Male",variable=gender,value="Male")
r1.pack()
r2=Radiobutton(root,text="Female",variable=gender,value="Female")
r2.pack()
root.mainloop()