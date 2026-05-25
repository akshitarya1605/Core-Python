def add(a, b):
    c = a + b
    print(c)


def mult(a, b):
    c = a * b
    print(c)


def sub(a, b):
    c = a - b
    print(c)


def div(a, b):
    c = a / b
    print(c)


def prime_number(a):
    # number = int(input("Enter the required number:"))
    count = 0

    for i in range(2, a):
        if a % i == 0:
            count += 1

    if count == 0:
        print("The given number is a prime number :", a)
    else:
        print("The given number is not a prime number:", a)


def reverse_number(a):
    # a=int(input("Enter the Required number:"))
    r = 0
    l = len(str(a))
    for i in range(l):
        d = a % 10
        r = r * 10 + d
        a //= 10
    print("the reverse of the given number is = ", r)


def palindrome_number(a):
    # a = int(input("Enter the number you want to reverse="))
    a1 = a
    r = 0
    l = len(str(a))
    for i in range(l):
        d = a % 10
        r = r * 10 + d
        a //= 10
    if r == a1:
        print("The given number is a palindrome because the initial number", a1, "is equal to its reverse", r)
    else:
        print("the given number is not palindrome because the initial number", a1, "is equal to its reverse", r)


def armstrong_number(a):
    # number =int(input("Enter the required number:"))
    n = a
    sum = 0
    rem = 0
    while n > 0:
        rem = n % 10
        sum = sum + (rem * rem * rem)
        n = n // 10

    if sum == a:
        print("Armstrong Number:", a)
    else:
        print("Not Armstrong Number:", a)


def alphabet_count(a):
    # name = str(input("Enter the name/word:"))
    for ch in "abcdefghijklmnopqrstuvwxyz":
        count = 0
        for letter in a:
            if ch == letter:
                count = count + 1
        if count != 0:
            print(ch, "count =", count)


def table_print(a):
    # n = int(input("enter the required number:"))
    for i in range(1, 11):
        print(a * i, end="\t")
    print("\n")


def triangle():
    for i in range(1, 6):  # rows from 1 to 5
        for j in range(1, i + 1):  # columns from 1 to i
            print(i, end="\t")
        print()


def diamond():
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


def same_place_reverse(a):
    word_list = a.split()

    for word in word_list:
        reversed_word = ""
        for char in word:
            reversed_word = char + reversed_word
        print(reversed_word, end=" ")


def bubble_sort():
    list = [100, 10, 11, 5, 13, 17, 88]
    for i in range(0, len(list)):
        for j in range(i + 1, len(list)):
            if list[i] > list[j]:
                temp = list[i]
                list[i] = list[j]
                list[j] = temp
        print(list[i], end=" ")


def note_count(a):
    notes = [500, 200, 100, 50, 20, 10, 5, 2, 1]
    # amount = 25266
    count = 0
    for i in notes:
        count = a // i
        if count > 0:
            print(i, " = ", count)
        a = a % i

def datetime(date):
    datetime.datetime.now()
