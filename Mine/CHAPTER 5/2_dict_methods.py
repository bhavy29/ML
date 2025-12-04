marks = {
    "Bhavy": 100,
    "A": 56,
    "C": 23
}

print(marks.items())

print(marks.keys())

print(marks.values())

marks.update({"Bhavy":99, "Chaudhary":59})
print(marks)

print(marks.get("Bhavy")) #if we write Bhavy2 then it gives NONE
print(marks["Bhavy"]) #if we write Bhavy2 then it gives an error

print(len(marks))