import random

word_list=["ardvark","inception","caesar"]

chosen_word=random.choice(word_list)
print("The chosen word is {}".format(chosen_word))

display=[]
for letter in chosen_word:
    display.append("_")
guess_word=" ".join(display)

# for i in range(len(chosen_word)):
#     if user_guess==chosen_word[i]:
#         display[i]=user_guess
# print(display)

# for i in range(len(chosen_word)):
#     if user_guess==chosen_word[i]:
#         display[i]=user_guess
#         guess_word=" ".join(display)
# print(guess_word)

lives=6
guess=False
while not guess:
    user_guess=input("Guess a letter: ").lower()
    for i in range(len(chosen_word)):
        if user_guess==chosen_word[i]:
            display[i]=user_guess
            guess_word=" ".join(display)
    print(guess_word)
    if user_guess not in chosen_word:
        lives-=1
        print("You have {} lives left.".format(lives))
        if lives==0:
            print("You lose!")
            guess=True
    if "_" not in guess_word:
        guess=True
        print("You win!")
    


