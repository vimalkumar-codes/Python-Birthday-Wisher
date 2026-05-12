import smtplib
import random
import pandas
import datetime as dt

my_email = "vimal2540.vk@gmail.com"
password = "hwmadhjzbupxpoyi"

today_month = dt.date.today().month
today_day = dt.date.today().day
today_tuple = (today_month, today_day)

data = pandas.read_csv("birthdays.csv")

birthdays_dict =  {(data_row["month"], data_row["day"]): data_row for (index, data_row) in data.iterrows()}

if today_tuple in birthdays_dict:
    file_path = f"letter_templates/letter_{random.randint(1,3)}.txt"
    birthday_person = birthdays_dict[today_tuple]
    with open(file_path) as letter_file:
        contents = letter_file.read()
        contents = contents.replace("[NAME]", birthday_person["name"])


    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=my_email, password=password)
        connection.sendmail(from_addr=my_email, to_addrs=birthday_person["email"], msg=f"Subject: Happy Birthday\n\n{contents}")



