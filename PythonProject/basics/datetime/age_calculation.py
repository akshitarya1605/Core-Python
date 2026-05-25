import datetime
dob = datetime.date(2007, 5, 16)
today = datetime.date.today()
age = today.year - dob.year
if (today.month, today.day) < (dob.month, dob.day):
    age -= 1
print("Your age is:", age)