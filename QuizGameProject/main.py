from question_model import Question
from data import question_data
from quiz_brain import QuizBrain


question_bank = []
for data in question_data:
    question = Question(data["question"], data["correct_answer"])
    question_bank.append(question)

qb = QuizBrain(question_bank)

while qb.still_has_questions():
    qb.next_question()

print("You've answered all questions. Congrats on finishing the quiz!!!.")
print(f"Your Final Score is {qb.score}/{qb.question_number}")
