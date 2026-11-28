# def caesarCipher():
#     var = input("Enter a message: ")
#     var2 = int(input("Enter a shift value: "))
#     var3 = ""
#     choice = input("Would you like to encrypt or decrypt? ")
#     if choice == "encrypt":
#         for i in var:
#             if i.isalpha():
#                 if i.isupper():
#                     var3 += chr((ord(i) + var2 - 65) % 26 + 65)
#                 else:
#                     var3 += chr((ord(i) + var2 - 97) % 26 + 97)
#             else:
#                 var3 += i
#         print(var3)
#     elif choice == "decrypt":
#         for i in var:
#             if i.isalpha():
#                 if i.isupper():
#                     var3 += chr((ord(i) - var2 - 65) % 26 + 65)
#                 else:
#                     var3 += chr((ord(i) - var2 - 97) % 26 + 97)
#             else:
#                 var3 += i
#         print(var3)
#     else:
#         print("Invalid input")
#     print(var3)
# caesarCipher()

alphabet = "abcdefghijklmnopqrstuvwxyz"
alphabet_list=list(alphabet)

def caesar(text,shift,direction):
    new_text = ""
    if direction == "decode":
            shift = -shift
    for letter in text:
        position = alphabet_list.index(letter)
        
        new_position = (position + shift) % 26
        new_letter = alphabet_list[new_position]
        new_text += new_letter
    print("The {}d text is {}".format(direction, new_text), end="\n\n")

# def encrypt(text, shift):
#     encrypted_text=""
#     for letter in text:
#         letter_index=alphabet_list.index(letter)
#         new_letter_index=(letter_index+shift)%26
#         new_letter=alphabet_list[new_letter_index]
#         encrypted_text+=new_letter
#     print("The encoded text is {}".format(encrypted_text),end="\n\n")

# def decrypt(text, shift):
#     decrypted_text=""
#     for letter in text:
#         letter_index=alphabet_list.index(letter)
#         new_letter_index=(letter_index-shift)%26
#         new_letter=alphabet_list[new_letter_index]
#         decrypted_text+=new_letter
#     print("The decoded text is {}".format(decrypted_text),end="\n\n")

# ciphering=True
# while ciphering:
#     direction=input("Would you like to encrypt or decrypt? (Type encode to encrypt and decode to decrypt) \n").lower()
#     text=input("Enter your message: \n")
#     shift=int(input("Enter your shift value: \n"))
#     if direction=="encode":
#         encrypt(text, shift)
#         choice=input("Would you like to encrypt or decrypt another message? (Type yes,y to continue or no,n to quit) \n").lower()
#         if choice=="yes" or choice=="y":
#             ciphering=True
#         else:
#             ciphering=False
#     elif direction=="decode":
#         decrypt(text, shift)
#         choice=input("Would you like to encrypt or decrypt another message? (Type yes to continue or no to quit) \n").lower()
#         if choice=="yes" or choice=="y":
#             ciphering=True
#         else:
#             ciphering=False
#     else:
#         print("Invalid input!!!, Check and Try again!!")

ciphering=True
while ciphering:
    direction=input("Would you like to encrypt or decrypt? (Type encode to encrypt and decode to decrypt) \n").lower()
    text=input("Enter your message: \n")
    shift=int(input("Enter your shift value: \n"))
    caesar(text, shift, direction)
    choice=input("Would you like to encrypt or decrypt another message? (Type yes,y to continue or no,n to quit) \n").lower()
    if choice=="yes" or choice=="y":
        ciphering=True
    else:
        ciphering=False
    