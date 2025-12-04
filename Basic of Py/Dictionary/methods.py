profile = {
    'name':"Bhavy", 'age':20, 'salary':100000
}

age = profile.get('age','Print when key is not available')
print(age)

keys = profile.keys()
print(keys)

values = profile.values()
print(values)

all_items = profile.items()
print(all_items)

popped = profile.pop('age')
print(popped) # 20
print(profile) # {'name': 'Bhavy', 'salary': 100000}

cleared = profile.clear()
print(profile) # {}

squares = {x: x*x for x in range(1,6)}
print(squares)  # {1: 1, 2: 4, 3: 9, 4: 16, 5: 25}