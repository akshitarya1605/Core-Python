class Armstrong:
    def check(self, n):
        t = n
        s = 0
        c = len(str(n))

        while n > 0:
            d = n % 10
            s = s + (d ** c)
            n = n // 10

        if t == s:
            print("The given number is a armstorng number")
        else:
            print("The given number is not a armstrong number")


num = int(input("Enter the number= "))
obj = Armstrong()
obj.check(num)
