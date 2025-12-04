age = int(input("Enter your age : "))

if age>=18:
    print("You can vote!")
elif age == -1:
    print("Enter valid age")
else:
    print("Sorry!")