#break
for i in range(1, 10):
    if i == 4:
        break
    print(i)

#continou
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

#proyek gabungan:tebak angka
rahasia = 7
while True:
    try:
        tebakan = int(input("Tebak angka antara 1 sampai 10: "))
    except ValueError:
        print("Masukkan angka yang valid.")
        continue
    if tebakan == rahasia:
        print("Selamat! Tebakanmu benar.")
        break
    print("Tebakanmu salah. Coba lagi!")
