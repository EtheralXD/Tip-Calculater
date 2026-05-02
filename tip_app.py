import tkinter as tk
from pathlib import Path
import sys

current_total = None
cur_total = 0

text_box = None
text_box2 = None
days = 0

current_tips = None
cur_tips = 0

tip_prec = None
tip_prec_act = 0


def app_dir() -> Path:
    if getattr(sys, 'frozen', False):
        return Path(sys.executable).parent
    return Path(__file__).parent

def calculate():
    global tip_prec_act

    if cur_tips and cur_total:
        tip_amount = int(cur_total * 0.04)
        #print(tip_amount)
        tip_prec_act = (tip_amount / cur_tips) * 100
        tip_prec.set(f'Tip Precent {tip_prec_act}%')

def add():
    global days

    add_total()
    add_tips()
    calculate()

    days += 1
    current_days.set(f'Total Days {days}')

def add_total():
    global cur_total
    user_input = text_box.get('1.0', tk.END).strip()

    if user_input:
        cur_total += int(user_input)
        current_total.set(f'Total Food {cur_total}')
        text_box.delete('1.0', tk.END)

def add_tips():
    global cur_tips
    user_input = text_box2.get('1.0', tk.END).strip()

    if user_input:
        cur_tips += int(user_input)
        current_tips.set(f'Total Tips {cur_tips}')
        text_box2.delete('1.0', tk.END)

def build_ui():
    global text_box, text_box2, current_total, current_tips, current_days, tip_prec
    root = tk.Tk()
    root.title("Tip Precent")

    current_days = tk.StringVar(value=f'Total Days {days}')
    tip_prec = tk.StringVar(value=f'Tip Precent {tip_prec_act}%')

    current_total = tk.StringVar(value=f'Total Food {cur_total}')
    current_tips = tk.StringVar(value=f'Total Tips {cur_tips}')

    label = tk.Label(root, textvariable=current_days)
    label.pack()

    label = tk.Label(root, textvariable=tip_prec)
    label.pack()

    label = tk.Label(root, textvariable=current_total)
    label.pack()

    text_box = tk.Text(root, height=1, width=5)
    text_box.pack()

    label = tk.Label(root, textvariable=current_tips)
    label.pack()

    text_box2 = tk.Text(root, height=1, width=4)
    text_box2.pack()

    add_button = tk.Button(root, text='Add', command=add)
    add_button.pack()

    root.minsize(200, 200)
    return root

if __name__ == "__main__":
    build_ui().mainloop()