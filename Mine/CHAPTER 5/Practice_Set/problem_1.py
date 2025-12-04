'''1. Write a program to create a dictionary of Hindi words with values as their English
translation. Provide user with an option to look it up! '''

trans = {
    "dodana":"run",
    "khana": "food",
    "sona": "sleep",
}

word = input("Enter the word: ")

print(trans[word])