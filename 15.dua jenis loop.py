#for-loop mengulang perintah sebanyak yang kita tentukan
#contoh for-loop
for i in range(5):  
    print("Perulangan ke-", i)

#tabel perkalian
for i in range(1, 6):
        print(f"{3} x {i} = {3 * i}")
  # Menambahkan baris kosong setelah setiap tabel perkalian

#menjumlahkan semua angka dari 1 sampai 10
total = 0
for i in range(1, 6):
    total += i
print("Jumlah semua angka dari 1 sampai 10 adalah:", total)


#while-loop mengulang perintah selama kondisi yang ditentukan bernilai True
#contoh while-loop
hitung = 1
while hitung <= 5:
    print(hitung)
    hitung = hitung + 1


kata = ""
while kata != "python":
    kata = input("kata sandi? ")
    print("masuk!")

