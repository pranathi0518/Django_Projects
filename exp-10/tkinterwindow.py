import tkinter as tk
from tkinter import messagebox
def displaybox():
    if(userentry.get()=="Mine"):
        text = "Welcome,"+userentry.get()
        messagebox.showinfo("Login is Successful",text)
    else:
        text = "Invalid Username or password"
        messagebox.showwarning("Login is Failed",text)
    root = tk.Tk()
    root.title("Login Form")
    root.geometry("450x450")
    userlabel = tk.Label(root,text="User Name:")
    userlabel.grid(row=30,column=10,padx=200)
    userentry = tk.Entry(root,width=10)
    userentry.grid(row=31,column=10,padx=200)
    passwordlabel = tk.Label(root,text="Password:")
    passwordlabel.grid(row=32,column=10,padx=200)
    passwordentry = tk.Entry(root,width=10,show="*")
    passwordentry.grid(row=33,column=10,padx=200)
    okbutton=tk.Button(root,text= "OK",command=displaybox)
    okbutton.grid(row=34,column=10,padx=100)
    root.mainloop()