a = int(input("Enter the number you want to reverse="))
r = 0
l = len(str(a))
for i in range(l):
    d = a % 10
    r = r * 10 + d
    a //= 10
print("reverse of the given number is =", r)

