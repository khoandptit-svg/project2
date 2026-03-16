import tkinter as tk
from tkinter import messagebox
import json

def add(): lb.insert(tk.END,e.get()) if e.get() else None; e.delete(0,tk.END)
def del_():
    if lb.curselection() and messagebox.askyesno("Xóa","Xóa?"):
        lb.delete(lb.curselection())
def done():
    i=lb.curselection()
    if i and not lb.get(i).startswith("✔"):
        lb.delete(i); lb.insert(i,"✔ "+lb.get(i))
def save(): json.dump(lb.get(0,tk.END),open("todo.json","w"))
def load():
    lb.delete(0,tk.END)
    try:
        [lb.insert(tk.END,x) for x in json.load(open("todo.json"))]
    except: pass

r=tk.Tk()
e=tk.Entry(r); e.pack(fill="x")
lb=tk.Listbox(r); lb.pack(fill="both",expand=1)
for t,f in [("Thêm",add),("Xóa",del_),("✔",done),("Lưu",save),("Tải",load)]:
    tk.Button(r,text=t,command=f).pack(side="left")
r.mainloop()
