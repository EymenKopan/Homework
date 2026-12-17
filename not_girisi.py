notlar = []

for i in range(5):
    not_degeri = int(input("Not Giriniz:"))
    notlar.append(not_degeri)

ortalama = sum(notlar) / len(notlar)
en_yuksek = max(notlar)
en_dusuk = min(notlar)

print("Ortalama:", ortalama)
print("En yüksek not:", en_yuksek)
print("En düşük not:", en_dusuk)