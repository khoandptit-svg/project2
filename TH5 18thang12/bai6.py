


import tkinter as tk
from tkinter import messagebox

def tinh():
    try:
        d = [float(e.get()) for e in entries]
        if any(x < 0 or x > 10 for x in d):
            raise ValueError
    except:
        messagebox.showerror("Lỗi", "Điểm phải là số trong [0,10]")
        return

    tb = sum(d) / 3
    xl = "Giỏi" if tb >= 8 else "Khá" if tb >= 6.5 else "Đạt" if tb >= 5 else "Trượt"
    lbl_kq.config(text=f"TB: {tb:.2f} | Xếp loại: {xl}")

root = tk.Tk()
root.title("Tính điểm TB")

entries = []
for i, m in enumerate(["Python", "DB", "Web"]):
    tk.Label(root, text=m).grid(row=i, column=0)
    e = tk.Entry(root)
    e.grid(row=i, column=1)
    entries.append(e)

tk.Button(root, text="Tính", command=tinh).grid(row=3, column=0, columnspan=2)
lbl_kq = tk.Label(root, text="TB:  | Xếp loại:")
lbl_kq.grid(row=4, column=0, columnspan=2)

root.mainloop()
