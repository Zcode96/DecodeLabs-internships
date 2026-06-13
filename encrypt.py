import string
import random

characters = "  " + string.ascii_letters + string.digits + string.punctuation
characters = list(characters)
key= characters.copy()
                
random.shuffle(key)

print(f"Characters: {characters}")
print(f"Key: {key}")

#Encrypt

plain_text = input("Enter the text to encrypt: ")
cipher_text=""

for letter in plain_text:
    index= characters.index(letter)
    cipher_text += key[index]

print(f"Original Text: {plain_text}")
print(f"Encrypted Text: {cipher_text}")

#Decrypt

cipher_text = input("Enter the text to decrypt: ")
plain_text=""

for letter in cipher_text:
        index= characters.index(letter)
        plain_text += key[index]

print(f"Encrypted Text: {cipher_text}")
print(f"Original Text: {plain_text}")

