a = float(input('Enter the obtained marks='))
if 90 < a and a <= 100:
    print("you have scored A+ grade")
elif 80 < a and a <= 90:
    print("you have scored A grade")
elif 70 < a and a <= 80:
    print("you have scored B grade")
elif 60 < a and a <= 70:
    print("you have scored c grade")
elif a > 0 and a <= 33:
    print("you have failed")
else:
    print("error")
