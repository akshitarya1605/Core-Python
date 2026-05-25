class Palindrome:
    def check(self, n):
        t = n
        r = 0

        while n > 0:
            d = n % 10
            r = r * 10 + d
            n = n // 10
        if t == r:
            print("the provided number is palindrome", r)
        else:
            print("the number is not palindrome", r)


num = int(input("Enter the number that you want to check = "))
obj = Palindrome()
obj.check(num)
