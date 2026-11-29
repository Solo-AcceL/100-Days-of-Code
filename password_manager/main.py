from tkinter import *
from tkinter import messagebox
import random
import pyperclip
import json

FONT = ("Lato", 10, "normal")
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
letters = list("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ")
numbers = list("0123456789")
symbols = list("!@#$%^&*()_+-=[]|?")


def password_generator()
    num_letters = random.randint(8, 10)
    num_numbers=random.randint(2, 4)
    num_symbols=random.randint(1, 4)
    pass_letters = [random.choice(letters) for _ in range(num_letters)]
    pass_numbers = [random.choice(numbers) for _ in range(num_numbers)]
    pass_symbols = [random.choice(symbols) for _ in range(num_symbols)]
    password = pass_letters + pass_symbols + pass_numbers
    random.shuffle(password)
    password = "".join(password)
    pyperclip.copy(password)
    password_entry.delete(0, END)
    password_entry.insert(0, password)
# ---------------------------- SEARCH PASSWORD ------------------------------#


def search():
    website = website_entry.get().title()
    try:
        with open("data.json", mode="r") as data_file:
            data = json.load(data_file)
            details = data[website]
            email = details['Email']
            password = details['Password']
    except KeyError:
        messagebox.showerror(title="ERROR!!!", message=f"Your {website} details do not exist")
    except FileNotFoundError:
        messagebox.showerror(title="ERROR!!!", message="Data File does not exist")
    else:
        messagebox.showinfo(title=f"Your {website} Details!!!", message=f"Email: {email}\n"
                                                                        f"Password: {password}")
# ---------------------------- SAVE PASSWORD ------------------------------- #


def store_data():
    website_data = website_entry.get()
    account_data = account_entry.get()
    password_data = password_entry.get()
    data_dict = {website_data: {
        "Email": account_data,
        "Password": password_data,
    }}

    if len(account_data) == 0 or len(password_data) == 0 or len(website_data)==0:
        messagebox.showwarning(title="Check Details", message="Please fill out the fields correctly!")
    else:
        try:
            with open("data.json", mode="r") as file:
                data = json.load(file)
        except FileNotFoundError:
            with open("data.json", mode="w") as dataf:
                json.dump(data_dict, dataf, indent=4)
        else:
            data.update(data_dict)
            with open("data.json", mode="w") as dataf:
                json.dump(data, dataf, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)
# ---------------------------- UI SETUP ------------------------------- #


window = Tk()
window.title("Password Manager")
window.config(padx=40, pady=40)

img = PhotoImage(file="logo.png")
canvas = Canvas(width=200, height=200)
canvas.create_image(100, 100, image=img)
canvas.grid(row=0, column=1)

website_text = Label(text="Website:", font=FONT)
website_text.grid(row=1, column=0)

website_entry = Entry(width=21)
website_entry.grid(row=1, column=1, sticky="EW")

account_id = Label(text="Email/Username:", font=FONT)
account_id.grid(row=2, column=0)

account_entry = Entry(width=35)
account_entry.insert(0, "y.vedant1502@gmail.com")
account_entry.grid(row=2, column=1, columnspan=2, sticky="EW")

password_text = Label(text="Password:", font=FONT)
password_text.grid(row=3, column=0)

password_entry = Entry(width=21)
password_entry.grid(row=3, column=1, sticky="EW")

gen_pass_btn = Button(text="Generate Password", font=FONT, highlightthickness=0, command=password_generator)
gen_pass_btn.grid(row=3, column=2, sticky="EW")

store_btn = Button(text="Store", font=FONT, width=36, command=store_data)
store_btn.grid(row=4, column=1, columnspan=2, sticky="EW")

search_btn = Button(text="Search", font=FONT, width=13, command=search)
search_btn.grid(row=1, column=2, sticky="EW")

window.mainloop()