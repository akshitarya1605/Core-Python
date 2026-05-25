n=str(input("Enter your name="))
for i in "abcdefghijklmnopqrstuvwxyz":
    count = 0
    for d in n:
        if i==d:
            count += 1
    if count != 0:
        print(i, "count =", count)

result = " ".join(r)
print(result)