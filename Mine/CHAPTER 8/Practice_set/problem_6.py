# 6. Write a python function which converts inches to cms.

def convert(inc):
    return 2.54*inc 

inc = float(input("Enter inches: "))
print(f"cms = {convert(inc)}")