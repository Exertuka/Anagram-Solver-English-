with open("english_words.txt", "r") as file:
    english_dictionary = file.read().splitlines()
with open("dutch_words.txt", "r") as file:
    dutch_dictionary = file.read().splitlines()
language = input("English / Dutch: ").lower()

Scrambled = input('Enter scrambled anagram: ')
Sorted = "".join(sorted(Scrambled))

if language == "english":
    for word in english_dictionary:
        Sorted_Word = "".join(sorted(word))
        if Sorted_Word == Sorted:
                print(f"Anagram found: {word}")
elif language == "dutch":
    for word in dutch_dictionary:
        Sorted_Word = "".join(sorted(word))
        if Sorted_Word == Sorted:
                print(f"Anagram found: {word}")