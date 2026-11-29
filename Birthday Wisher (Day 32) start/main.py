import smtplib
import datetime as dt
import random

email = "akira.lighter@gmail.com"
password = "abcd1234@"

with open("quotes.txt") as f:
    content = f.readlines()
    quote = random.choice(content)

today = dt.datetime.now()
weekday = today.weekday()
my_DOB = dt.datetime(year=2000, month=2, day=15)

if weekday == 0:
    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=email, password=password)
        connection.sendmail(from_addr=email,
                            to_addrs="y.vedant1502@gmail.com",
                            msg=f"Subject: Have some Motivation!!!\n\n{quote}")


# email2 = "eren.founding@yahoo.com"
# password2 = "swbdwaiekxeggsmk"
#
# with smtplib.SMTP("smtp.mail.yahoo.com") as connection:
#     connection.starttls()
#     connection.login(user=email2, password=password2)
#     connection.sendmail(from_addr=email2,
#                         to_addrs=email,
#                         msg="Subject:Sono Na Wa\n\nMy name is Eren Jaeger and I'm not gonna stop till "
#                             "I destroy every living thing that tries to take my freedom.")