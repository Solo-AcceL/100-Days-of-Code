from tkinter import *
from quiz_brain import QuizBrain

THEME_COLOR = "#375362"
FONT = ("MonoLisa", 16, "italic")


class QuizKinter:
    def __init__(self, quiz_brain: QuizBrain):
        self.quiz = quiz_brain
        self.window = Tk()
        self.window.title("Quizzler")
        self.window.config(padx=20, pady=20, bg=THEME_COLOR)

        self.score = Label(text="Score :", fg="white", bg=THEME_COLOR, font=("cascadia code", 12, "bold"))
        self.score.grid(row=0, column=1)

        self.canvas = Canvas(width=300, height=250)
        self.question_text = self.canvas.create_text(150, 125, width=280, text="Question", font=FONT, fill=THEME_COLOR)
        self.canvas.grid(column=0, row=1, columnspan=2, pady=50)

        check_img = PhotoImage(file="images/true.png")
        self.check_btn = Button(image=check_img, highlightthickness=0, command=self.true)
        self.check_btn.grid(row=2, column=0)

        cross_img = PhotoImage(file="images/false.png")
        self.cross_btn = Button(image=cross_img, highlightthickness=0, command=self.false)
        self.cross_btn.grid(row=2, column=1)

        self.get_question()

        self.window.mainloop()

    def get_question(self):
        self.canvas.config(bg="white")
        if self.quiz.still_has_questions():
            self.score.config(text=f"Score : {self.quiz.score}")
            q_text = self.quiz.next_question()
            self.canvas.itemconfig(self.question_text, text=q_text)
        else:
            self.final()
            self.check_btn.config(state="disabled")
            self.cross_btn.config(state="disabled")

    def true(self):
        is_correct = self.quiz.check_answer("True")
        self.feedback(is_correct)

    def false(self):
        is_correct = self.quiz.check_answer("False")
        self.feedback(is_correct)

    def feedback(self, is_correct):
        if is_correct:
            self.canvas.config(bg="green")
        else:
            self.canvas.config(bg="red")
        self.window.after(1000, self.get_question)

    def final(self):
        self.canvas.itemconfig(self.question_text, text=f"Your final score was: {self.quiz.score}/{self.quiz.question_number}")




