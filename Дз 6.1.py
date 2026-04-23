import string
alphabet = string.ascii_letters
text1 = input("Введіть текст: (a-Z): ")
letter1 = text1[0]
letter2 = text1[2]
index1 = alphabet.find(letter1)
index2 = alphabet.find(letter2)
final = alphabet[index1 : index2 + 1]
print(final)