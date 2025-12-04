num = "20"
print(num * 10) #20202020202020202020

name = "Bhavy"
last = "Chaudhary"

print(name+last) # BhavyChaudhary
# print(name+100) # Error
print(name.lower())

str = "Hello my name is Bhavy"
print("name" in str)    # True

'''
upper
title -> This is python to This Is Python
swapcase() -> aBcD to AbCd
capitalize() -> bhavy to Bhavy
'''

text = "Python Programming"
print(text.find("tho")) #2
print(text.replace("Python","Java")) # Java Programming

str = "a,b,c"

s = str.split(",")
print(s)  # ['a', 'b', 'c']

print(",".join(s))  # a,b,c

txt1 = "Python"
print(txt1.startswith("P"))  # true
print(txt1.endswith("n"))  # true
print(txt1.isalpha())  # true