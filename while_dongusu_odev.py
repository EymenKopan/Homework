start = int(input("Başlangıç sayısını girin:"))
end = int(input("Bitiş sayısını girin:"))

if start > end:
    start, end = end, start

total = 0
number = start + 1

while number < end:
    total += number
    number += 1

print("Aradaki Sayıların Toplamı", total)