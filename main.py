import random
karakterler = "()'<>£$½{[]}\_,.:;`~¨æ|+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

uzunluk = int(input("Şifre uzunluğunu giriniz: "))
sifre = ""
for i in range(uzunluk):
    sifre += random.choice(karakterler)
print("Oluşturulan şifre: ", sifre)