name = input("Full Name: ")

v = "aeiouAEIOU"
vowels = 0
consonants = 0
ascii = []
reverse = ""
unique = []
first = None

for char in name:
    ascii.append(char)
    reverse = char + reverse

for char in name:
    if char.isalpha():
        if char in v:
            vowels += 1
        else:
            consonants += 1
    if char not in unique and char != " ":
        unique.append(char)

for char in name:
    if name.count(char) == 1 and char != " ":
        first = char
        break

palindrome = name.lower() == reverse.lower()
unique.sort()

print("Vowels:", vowels)
print("Consonants:", consonants)
print("ASCII Values:", ascii)
print("Reversed Name:", reverse)
print("Is Palindrome:", palindrome)
print("Unique Letters (sorted):", unique)
print("First Non-Repeating Character:", first)
