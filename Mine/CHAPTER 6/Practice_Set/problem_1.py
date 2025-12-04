# 1. Write a program to find the greatest of four numbers entered by the user.

a =int(input("Enter numbers: "))
b =int(input("Enter numbers: "))
c =int(input("Enter numbers: "))
d =int(input("Enter numbers: "))

if((a>b) and (a>c) and (a>d)):
    print(a,"is greatest number")

elif((b>a) and (b>c) and (b>d)):
    print(b,"is greatest number")

elif((c>a) and (c>b) and (c>d)):
    print(c,"is greatest number")

elif((d>a) and (d>b) and (d>c)):
    print(d,"is greatest number")