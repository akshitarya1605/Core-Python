class Diamond:
    def
r = 4
for i in range(1, 10, 2):
    for j in range(r, 0, -1):
        print(end="\t")
    r -= 1
    for k in range(1, i + 1):
        print("*", end="\t")
    print()
r = 1
for i in range(7, 0, -2):
    for j in range(0, r):
        print(end="\t")
    r += 1
    for k in range(i):
        print("*", end="\t")
    print()
