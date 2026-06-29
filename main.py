import pandas as pd
import datetime as dt
import random
import smtplib

# data={
#     "name":["Mum","Dad","gf"],
#     "email":["fake_mom@gmail.com","fake_dad@gmail.com","fake@gmail.com"],
#     "year":[1975,1960,1999],
#     "month":[12,1,7],
#     "day":[7,1,20]
# }
# df=pd.DataFrame(data)
# df.to_csv("birthdays.csv",index=False)

df = pd.read_csv("birthdays.csv")
current_month = dt.datetime.now().month
current_day= dt.datetime.now().day

my_email="fake_email@gmail.com"
my_password="fake_password"

letters=["letter_1.txt","letter_2.txt","letter_3.txt"]

for _, row in df.iterrows():
    random_letter=random.choice(letters)
    if row['day'] == current_day and row['month'] == current_month:
        with open(random_letter,"r") as letter_file:
            filedata=letter_file.read()
            filedata =filedata.replace("[NAME]",row["name"])

        with smtplib.SMTP("smtp.gmail.com",587) as connection:
            connection.starttls()
            connection.login(user=my_email,password=my_password)
            connection.sendmail(from_addr=my_email,to_addrs=row['email'],msg=f"Subject: Birthday\n\n{filedata}")
