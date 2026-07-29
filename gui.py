import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo
w = tk.Tk()
w.configure(bg='blue')
w.geometry('300x200')
w.title('Aisyah from 2026')
w.resizable(False,False)

fr = ttk.Frame(w)
fr.pack(padx=10,pady=5,fill='x',expand=True)

lb = ttk.Label(fr, text= 'Hello! are you Aisyah from years later?')
lb.pack(padx=1,fill='x',expand=True)

def klik():
    pesan = ('''Hello-! this is Aisyah Nurul Syawalia from July, 29th 2026! 
    and now i should've speak to my future self didn't i??
    well...Insha Allah if i have long life..and you can see this
    this is where you actually start to get into programming!
    this is where you have a stress because of managing time
    and school of course haha why would i amost forget that??
    Lastly, i just want you to see this message years later
    i wanna know if Allah actually make my dream comes true!
    soo what's your job?? Ai engineer? Cyber Security? Psychologist?
    or maybe something else?? whatever is that but goodluck to myself now
    and to YOU of course my future self!! that's all i want to say, please 
    still believe in Allah and i actually expect you to live in different countries!
    lolololol!!! and...yeah..Goodbye!''')
    showinfo(message=pesan)



t = ttk.Button(fr,text='yes',command=klik)
t.pack(padx=10,pady=5,fill='x',expand=True)

t = ttk.Button(fr,text='no')
t.pack(padx=10,pady=5,fill='x',expand=True)



w.mainloop()