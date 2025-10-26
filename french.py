from tkinter import *
import pandas
from random import choice

BG_COLOR = "#B1DDC6"
current_card = {}
learning = {}
try:
    word_data = pandas.read_csv("words_to_learn.csv")
except FileNotFoundError:
    original_data = pandas.read_csv("french_words.csv")
    learning = original_data.to_dict(orient="records")
else:
    learning = word_data.to_dict(orient="records")


def next_card():
    global current_card, flip_timer
    window.after_cancel(flip_timer)
    current_card = choice(learning)
    canvas.itemconfig(language_text, text="French", fill="black")
    canvas.itemconfig(word_text, text=current_card["French"], fill="black")
    canvas.itemconfig(canvas_image, image=card_french)
    flip_timer = window.after(2000, flip_card)

def knew():
    learning.remove(current_card)
    next_card()
    data = pandas.DataFrame(learning)
    try:
        data.to_csv("words_to_learn.csv", index=False)
    except FileNotFoundError:
        pass


def flip_card():
    canvas.itemconfig(language_text, text="English", fill="white")
    canvas.itemconfig(canvas_image, image=card_english)
    canvas.itemconfig(word_text, text=current_card["English"], fill="white")



window = Tk()
window.title("Flashy")
window.config(padx=50, pady=50, bg = BG_COLOR)

flip_timer = window.after(3000, flip_card)

canvas = Canvas(height=526, width=800)
card_french= PhotoImage(file="images/card_front.png")
card_english = PhotoImage(file="images/card_back.png")
canvas_image = canvas.create_image(400, 263, image=card_french)
language_text = canvas.create_text(400, 150, text="", fill="black",font=("Arial", 40, "italic"))
word_text = canvas.create_text(400, 260, text="", fill="black",font=("Arial", 60, "bold"))
canvas.grid(column=0, row=0, columnspan=2)

wrong_image = PhotoImage(file="images/card_front.png")
unknown_button = Button(image=wrong_image, highlightthickness=0, command=next_card, text="Unknown")
unknown_button.grid(column=0, row=1)

right_image = PhotoImage(file="images/card_back.png")
known_button = Button(image=right_image, highlightthickness=0, command=knew, text="Known")
known_button.grid(column=1, row=1)










window.mainloop()