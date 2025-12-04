# 2. Write a python program using function to convert Celsius to Fahrenheit.

def convert(cel):
    return cel*1.8 + 32

cel = float(input("Enter celsius: "))
print(f"Fahrenheit = {convert(cel)}")