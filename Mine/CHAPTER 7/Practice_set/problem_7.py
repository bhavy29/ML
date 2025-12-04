# 7. Write a program to print the following star pattern.
'''
For n = 3
  *
 ***
*****
'''

n = int(input("Enter number : "))

for i in range(1,n+1):                    # print give new line automatically
    print(" " * (n-i), end="")            # end="" mean that print will not give new line
    print("*" * (2*i-1), end="")
    print("")          # give new line 