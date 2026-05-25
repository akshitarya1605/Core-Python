class Alphabet:
    def find(self, n):
        for i in "abcdefghijklmnopqrstuvwxyz":
            count = 0
            for d in n:
                if i == d:
                    count += 1s
            if count != 0:
                print(i, "count =", count)

n= str(input("Enter the name="))
obj=Alphabet()
obj.find(n)