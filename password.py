import random
caratteri = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
nome = input('USERNAME:')
numeri = int(input('NUMERO CARATTERI:'))
password = ""
for i in range(numeri):
    password +=random.choice(caratteri)
print(password)
