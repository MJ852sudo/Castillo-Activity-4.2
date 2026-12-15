sentence = input("Sentence: ")

count = 0

for char in sentence:
    if char.lower() in "aeiou":
        count += 1

print(f"Vowels: {count}")