with open("english_words.txt", "r") as file:
    real_dictionary = file.read().splitlines()
Scrambled = input('Enter scrambled anagram: ')
Sorted = "".join(sorted(Scrambled))
print(f"Alphabetically sorted: {Sorted}")

for word in real_dictionary:
    Sorted_Word = "".join(sorted(word))
    if Sorted_Word == Sorted:
        print(f"Anagram found: {word}")