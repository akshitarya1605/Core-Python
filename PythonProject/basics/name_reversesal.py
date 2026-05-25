n=str(input("Enter the name you want to reverse="))
'''r=""
for char in n:
    r = char + r
print(r)'''
words= n.split()
r=[]
for word in words:
    r.append(word[::-1])
rev=" ".join()
print(rev)
