# a = int(input("Enter the number to be checked = "))
# s = 0
# f = str(a)
# l = len(f)
# for digit in f:
#     s += int(digit) ** l
#     if s == a:
#         print(a, "is a armstrong number")
#     else:
#         print("no")

number =int(input("Enter the required number:"))
n = number
sum = 0
rem = 0
while n > 0:
    rem = n % 10
    sum = sum + (rem * rem * rem)
    n = n // 10
    if sum == number:
        print("Armstrong Number:", number)
    else:
        print("Not Armstrong Number:", number)