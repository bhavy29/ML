prices = [100,200,300]

discount = 10

final = []

for i in prices:
    final_price = i - (i*discount/100)
    final.append(final_price)

print(final)