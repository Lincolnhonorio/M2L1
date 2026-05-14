import random

elementos = "+-/*!&$#?=@<>abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
pass_length = int(input("Insira o comprimento da senha: "))

password = ""
for i in range(pass_length):
    password += random.choice(elementos)
    
print(password)