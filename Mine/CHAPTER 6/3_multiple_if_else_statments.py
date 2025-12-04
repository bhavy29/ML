a = int(input("Enter your age: "))

if(a%2 == 0):
    print("Age is even")

else:
    print("Age is odd")


if(a>=18):
    print("You are above the age of consent")
    print("Good for you")

elif(a<0):
    print("You enter wrong age")

elif(a==0):
    print("You are entering 0 which is not valid age")

else:
    print("You are below the age of consent") 

print("----------Thank You----------")