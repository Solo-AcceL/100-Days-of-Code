import random
letters=list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers=list("0123456789")
symbols=list("!@#$%^&*()_+-=[]|?")

def pyPasswordGenerator():
    # length=int(input("How many characters do you want your password to be? "))
    num_letters=random.randint(4,6)
    num_numbers=random.randint(2,4)
    num_symbols=random.randint(1,2)
    password=[]
    for i in range(num_letters):
        password.append(random.choice(letters))
    for i in range(num_numbers):
        password.append(random.choice(numbers))
    for i in range(num_symbols):
        password.append(random.choice(symbols))
    random.shuffle(password)
    password="".join(password)
    print(password)

pyPasswordGenerator()