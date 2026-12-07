import random

gizli_sayi = random.randint(1, 100)
tahmin = 0
deneme = 0

print("1 ile 100 arasında bir sayı tuttum!")

while tahmin != gizli_sayi:
    tahmin = int(input("Bir sayı tahmin et: "))
    deneme += 1

    if tahmin < gizli_sayi:
        print("Daha büyük bir sayı söyle")
    elif tahmin > gizli_sayi:
        print("Daha küçük bir sayı söyle")
    else:
        print(f"Tebrikler, {deneme} denemede bildin!")
