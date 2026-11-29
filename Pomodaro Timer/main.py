from tkinter import *
import math
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "advent"
WORK_MIN = 1
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None
# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text="00:00")
    label1.config(text="Timer")
    label2.config(text=" ")
    global reps
    reps = 0
# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1
    long_work = WORK_MIN * 60
    short_break = SHORT_BREAK_MIN * 60
    long_break = LONG_BREAK_MIN * 60
    if reps % 8 == 0:
        countdown(long_break)
        label1.config(text="BIG BOY BREAK!!!", fg=RED)
    elif reps % 2 == 0:
        countdown(short_break)
        label1.config(text="BREAK!!!", fg=PINK)
    else:
        countdown(long_work)
        label1.config(text="WORK TIME", fg=GREEN)
# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def countdown(count):
    min = (math.floor(count/60))
    sec = count % 60
    if sec < 10:
        sec = f"0{sec}"
    if min == 0:
        min = "00"
    time = f"{min}:{sec}"
    canvas.itemconfig(timer_text, text=time)
    if count>0:
        global timer
        timer = window.after(1000, countdown, count-1)
    else:
        start_timer()
        checkmark = ""
        for _ in range(math.floor(reps/2)):
            checkmark += "✔"
        label2.config(text=checkmark)
# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Efficiency Tomato Timer")
window.config(padx=100, pady=50, bg=YELLOW)

label1 = Label(text="Timer", font=("Abel", 40, "bold"))
label1.config(pady=20, bg=YELLOW, fg=GREEN, highlightthickness=0)
label1.grid(row=0, column=1)

label2 = Label(fg=GREEN, bg=YELLOW, highlightthickness=0)
label2.grid(column=1, row=3)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=img)
timer_text = canvas.create_text(104, 134, text="00:00", fill="white", font=(FONT_NAME, 28, "bold"))
canvas.grid(column=1, row=1)

btn1 = Button(text="Start", font=("cascadia code", 8, "bold"), fg="black", bg="white", highlightthickness=0,
              command=start_timer)
btn1.grid(column=0, row=2)

btn2 = Button(text="Reset", font=("cascadia code", 8, "bold"), fg="black", bg="white", highlightthickness=0,
              command=reset_timer)
btn2.grid(column=2, row=2)

window.mainloop()