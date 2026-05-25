a = int(input("Enter the number you want to reverse="))
a1=a
r = 0
l = len(str(a))
for i in range(l):
    d = a % 10
    r = r * 10 + d
    a //= 10
if r==a1:
    print("The given number is a palindrome because the initial number" ,a1 ,"is equal to its reverse",r)
else:
    print("the given number is not palindrome because the initial number" ,a1 ,"is equal to its reverse",r)