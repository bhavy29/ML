# 4. Write a recursive function to calculate the sum of first n natural numbers.

def sum(n):
    if(n == 1 or n == 0):
        return 1
    return n + sum(n-1)

n = int(input("Enter n: "))

print(f"Sum of first {n} nutural number is {sum(n)}")