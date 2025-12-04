def count_down(num):
    while num>0:
        yield num  # yield values one at a time
        num -= 1

for number in count_down(5):
    print(number)

# O/P
'''
5
4
3
2
1
'''