import string

with open('example.txt', 'r', encoding='utf-8') as file:
    text = file.read()


translator = str.maketrans('', '', string.punctuation)
text = text.translate(translator)

words = text.split()
if not words:
    exit()

max_length = max(len(word) for word in words)
max_words = [word for word in words if len(word) == max_length]

for word in max_words:
    print(word)