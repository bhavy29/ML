name = "Bhavy"

print(name[0:3])

print(name[-4:-1])
print(name[1:4])

print(name[:4])         # 0 : 4
print(name[1:])         # 1 : 4

print(name[1:4:2])

a = "abcdefghijklmnopqrstuvwxyz"

print(a[1:7:5]) #ans is bg
                   # step-1--> a[1:7]
                   # step-2--> bcdefg  (7 - 1 letters)
                   # step-3--> now b will be index as 0 and point 5th position 