import random

tutulan_sayi = random.randint(1, 10)
hak = 5

for deneme in range(1, hak + 1):
    tahmin = int(input(f"{deneme}. hakkın - 1 ile 10 arasında bir sayı tahmin et: "))

    if tahmin == tutulan_sayi:
        print(f"Tebrikler, {deneme}. denemede doğru bildin!")
        break
    else:
        kalan = hak - deneme
        if kalan > 0:
            print(f"Yanlış tahmin! Kalan hakkın: {kalan}")
else:
    print(f"Kaybettin! Tutulan Sayı {tutulan_sayi} idi.")