text = input("Enter a text: ")

char_count = len(text)
word_count = len(text.split())

sentence_count = (text.count('.') + text.count('!') + text.count('?'))
english_letters = len([c for c in text if c.isalpha()])

print(f"char count: {char_count}")
print(f"word count: {word_count}")
print(f"sentence count: {sentence_count}")
print(f"english letters: {english_letters}")