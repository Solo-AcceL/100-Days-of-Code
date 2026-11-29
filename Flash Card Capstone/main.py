from tkinter import *
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"
lang = {}
new_data = {}

try:
    df = pd.read_csv("data/yet_to_learn.csv")
except FileNotFoundError:
    new_df = pd.read_csv("data/french_words.csv")
    new_data = new_df.to_dict(orient="records")
else:
    new_data = df.to_dict(orient="records")


def next_card():
    global lang, flip
    window.after_cancel(flip)
    lang = random.choice(new_data)
    french_word = lang["French"]
    canvas.itemconfig(title, text="French", fill="black")
    canvas.itemconfig(word, text=french_word, fill="black")
    canvas.itemconfig(image, image=card_f)
    flip = window.after(5000, func=flip_card)


def flip_card():
    canvas.itemconfig(image, image=card_b)
    canvas.itemconfig(title, text="English", fill="white")
    english_word = lang["English"]
    canvas.itemconfig(word, text=english_word, fill="white")


def known():
    new_data.remove(lang)
    data = pd.DataFrame(new_data)
    data.to_csv("./data/yet_to_learn.csv", index=False)
    next_card()


window = Tk()
window.title("Flash Cards")
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

flip = window.after(3000, func=flip_card)

canvas = Canvas(width=800, height=526, highlightthickness=0, bg=BACKGROUND_COLOR)
card_f = PhotoImage(file="./images/card_front.png")
card_b = PhotoImage(file="./images/card_back.png")
image = canvas.create_image(400, 263, image=card_f)
title = canvas.create_text(400, 140, text="", font=("Advent", 28, ('bold', 'italic')))
word = canvas.create_text(400, 263, text="", font=("cascadia code", 48, ('bold', 'normal')))
canvas.grid(row=0, column=0, columnspan=2)

check = PhotoImage(file="./images/right.png")
check_btn = Button(image=check, highlightthickness=0, command=known)
check_btn.grid(row=1, column=1)

cross = PhotoImage(file="./images/wrong.png")
cross_btn = Button(image=cross, highlightthickness=0, command=next_card)
cross_btn.grid(row=1, column=0)

next_card()

window.mainloop()