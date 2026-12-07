# Challenge #1
# Creating Your First Dictionary
'''
student = {
    "name": "Mahendra",
    "age": 25,
    "score": 90
}

print(student)

# Challenge #2
# Accessing Dictionary Values

student = {
    "name": "Mahendra",
    "age": 25,
    "score": 90
}

print("Name: ", student["name"])
print("Age: ", student["age"])
print("Score: ", student["score"])

# Challenge #3
# Adding a New Key-value Pair

student = {
    "name": "Mahendra",
    "age": 25,
    "score": 90
}

student["city"] = "Kathmandu"

print(student)

# Challenge #4
# Updating an Existing Value

student = {
    "name": "Mahendra",
    "age": 25,
    "score": 90,
    "city": "Kathmandu"
}

student["score"] = 95

print(student)

# Challenge #5
# Removing a Key-value Pair

student = {
    "name": "Mahendra",
    "age": 25,
    "score": 90,
    "city": "Kathmandu"
}

del student["city"]

print(student)

# Challenge #6
# Checking Whether a Key exists

student = {
    "name": "Mahendra",
    "age": 25,
    "score": 90
}

if "city" in student:
    print("City Exists")

else:
    print("City does not exists")


# Challenge #7
# Word Frequency Using a Dictionary

sentence = input("Enter a sentence: ").lower()

words = sentence.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] = frequency[word] + 1

    else:
        frequency[word] = 1

print(frequency)

# Challenge #8
# Character Frequency Using a Dictionary

word = input("Enter a word: ").lower()

frequency = {}

for character in word:
    if character in frequency:
        frequency[character] = frequency[character] + 1

    else:
        frequency[character] = 1

print(frequency)


# Challenge #9
# Number Frequency Using Dictrionary

number = input("Enter a number: ").split()

frequency = {}

for num in number:
    num = int(num)
    if num in frequency:
        frequency[num] = frequency[num] + 1

    else:
        frequency[num] = 1

print(frequency)

# Challenge #10
# Vowel Frequency Using Dictionary

word = input("Enter a word: ").lower()

vowel = {}

for char in word:
    if char in "aeiou":
        if char in vowel:
            vowel[char] = vowel[char] + 1

        else:
            vowel[char] = 1

print(vowel)

# Challenge #11
# Constant Frequency Using Dictionary

word = input("Enter a word: ").lower()

constant = {}

for char in word:
    if char.isalpha() and char not in "aeiou":
        if char in constant:
            constant[char] = constant[char] + 1

        else:
            constant[char] = 1

print(constant)

# Challenge #12
# Digit Frequency Using Dictionary

number = input("Enter the number: ")

frequency = {}

for num in number:

    if num in frequency:
        frequency[num] = frequency[num] + 1

    else:
        frequency[num] = 1

print(frequency)
'''
# Challenge #13
# First Repeating Character Using Dictionary

word = input("Enter a word: ").lower()

frequency = {}
found = False

for character in word:
    if character in frequency:
        print("First repeating character:", character)
        found = True
        break

    else:
        frequency[character] = 1
if not found:
    print("No repeating character")







