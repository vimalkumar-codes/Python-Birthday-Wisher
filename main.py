import smtplib

my_email = "vimal2540.vk@gmail.com"
password = "hwmadhjzbupxpoyi"

with smtplib.SMTP("smtp.gmail.com", 587) as connection:
    connection.starttls()
    connection.login(user=my_email, password= password)
    connection.sendmail(
        from_addr=my_email,
        to_addrs="vimalkumar.codes@gmail.com",
        msg="Subject: Hello World\n\nThis is body of my email."
    )
