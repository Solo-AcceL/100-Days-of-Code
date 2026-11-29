with open("./Input/Names/invited_names.txt") as names:
    list_of_names = names.readlines()

new_names = []
for i in range(len(list_of_names)):
    new_names.append(list_of_names[i].strip())

with open("./Input/Letters/starting_letter.txt") as letter:
    letter_content = letter.read()
    for name in new_names:
        new_letter = letter_content.replace("[name]", name)
        with open(f"./Output/ReadyToSend/letter_to_{name}.txt", mode="w") as letter1:
            letter1.write(new_letter)





