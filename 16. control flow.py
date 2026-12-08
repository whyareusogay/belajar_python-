#if di dalam flow
for i in range(1,5):
    if i % 2 == 0:
        print(i, "adalah bilangan genap")
    else:
        print(i, "adalah bilangan ganjil")

#for-loop pada string
for huruf in "python":
    print(huruf) 

#mehitung huruf
kata ="banana" 
jumlah = 0
for huruf in kata :
    if huruf == "a":
        jumlah = jumlah + 1
print(jumlah)

#error
umur=int(input("masukkan umur anda: "))
print(f"tahun depan {umur + 1}")

# try and except
try:
    bagi = int(input("masukkan umur anda: "))
    print(10 / bagi)
except ValueError:
    print("umur yang dimasukkan tidak valid")
except ZeroDivisionError:
    print("terjadi pembagian dengan nol")

