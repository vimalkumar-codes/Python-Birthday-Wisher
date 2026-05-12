
# import smtplib
#
# my_email = "vimal2540.vk@gmail.com"
# password = "hwmadhjzbupxpoyi"
#
# with smtplib.SMTP("smtp.gmail.com", 587) as connection:
#     connection.starttls()
#     connection.login(user=my_email, password= password)
#     connection.sendmail(
#         from_addr=my_email,
#         to_addrs="vimalkumar.codes@gmail.com",
#         msg="Subject: Hello World\n\nThis is body of my email."
#     )

# now = dt.datetime.now()
# print(now.year)
# print(now.month)
# print(now.day)
# print(now.hour)
# print(now.minute)
# print(now.weekday())
#
# dob = dt.datetime(year=1998, month=7, day=1)
# print(dob)

import datetime as dt
import random
import smtplib

my_email = "vimal2540.vk@gmail.com"
password = "hwmadhjzbupxpoyi"

now = dt.datetime.now()
week_day = now.weekday()

if week_day == 1:
    with open("quotes.txt", "r") as file:
        quotes = file.readlines()
        quote = random.choice(quotes)

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(
           from_addr=my_email,
           to_addrs="vimalkumar.codes@gmail.com",
           msg=f"Subject: Monday motivation\n\n{quote}"
           )

