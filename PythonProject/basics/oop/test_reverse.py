class Reverse:
    def rev(self, n):
        r = 0

        while n > 0:
            d = n % 10
            r = r * 10 + d
            n = n // 10

        print("Reversed number is = ", r)


num = int(input("Enter the number you want to reverse= "))
obj = Reverse()
obj.rev(num)
