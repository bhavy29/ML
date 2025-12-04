# 5. Write a program to find the sum of first n natural numbers using while loop.

n = int(input("Enter a number: "))
sum = 0
for i in range(1,n+1):
    sum = sum + i
    i =+ 1

print("Sum = ", sum)