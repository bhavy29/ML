# 4. Write a program to find whether a given number is prime or not.

a = int(input("Enter a number: "))

i = 2
while (i<a):
    if(a%i==0):
        print("Prime")
        break
    else:
        print("Not Prime")
        break
    i += 1