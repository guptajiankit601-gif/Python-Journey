word = input("Enter a word: ")

if len(word) == 0:
    print("The word is empty.")
if word[0].lower() in ['a', 'e','i','o' ,'u']:
    print("The word starts with a vowel.")
else:
    print("The word does not start with a vowel.")
