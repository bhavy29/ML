lst = [1,2,3,4,5]
lst[0] = "Hello"
print(lst) # ['Hello', 2, 3, 4, 5]

lst[0:3] = 10,20,30
print(lst) # [10, 20, 30, 4, 5]

lst2 = [21,324,45,6,4]
print(lst+lst2) # [10, 20, 30, 4, 5, 21, 324, 45, 6, 4] --> conncat

print(lst * 2)  # [10, 20, 30, 4, 5, 10, 20, 30, 4, 5] --> repet

print(4 in lst) # True 
print(40 not in lst) # True 

lst3 = lst.copy()