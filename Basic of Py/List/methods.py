a = [1,2,3]
a.append(4)
print(a) # [1,2,3,4]

b = [1,2,3]
a.append(b)
print(a) # [1, 2, 3, 4, 1, 2, 3]

c = [1,2,3,5]
c.insert(3,"Space for 4")
print(c) # [1, 2, 3, 'Space for 4', 5]

c.remove(2)
print(c) # [1, 3, 'Space for 4', 5]

c.pop(2) # --> index
print(c) # [1, 3, 5]

lst = [1,2,3,4,5,6,7]
lst.clear()
print(lst)  # []

lst1 = [1,2,3,4,5,6,7]
index = a.index(4) # --> We insert DATA
print(index)  # 3

lst2 = [1,1,1,2,3,4,"Bhavy",1,1,1,3,45,54,2]
count = lst2.count(2)
print(count) # 2

count1 = lst2.count('2')
print(count1) # 0

lst3 = [23,234,13,14254,141,11,1]
lst3.sort()
print(lst3) # [1, 11, 13, 23, 141, 234, 14254]
lst3.reverse()
print(lst3) # [14254, 234, 141, 23, 13, 11, 1]

lst4 = [312,-1,0,-21,123,1,13,1]
print(min(lst4))
print(max(lst4))

lst5 = [1,2,3]
lst6 = [3,4,5]

s1 = set(lst5)
s2 = set(lst6)

s3 = s1.intersection(s2)
print(s3)  # {3}

# squares = []
# for i in range(1,11):
#     squares.append(i ** 2)
# print(squares)    # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# [expression item lterable(range) condition(optional)]
squares = [i**2 for i in range(1,11)]
print(squares)    # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]
