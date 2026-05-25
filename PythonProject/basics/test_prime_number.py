for m in range(2, 101):
    count = 0
    for i in range(2, m):
        if m % i == 0:
            count += 1
    if count == 0:
        print('prime number:', m)
