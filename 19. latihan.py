for i in range(1,11):
    print(f"7 x {i} = {7*i}")

total = 0
for i in range(1,11):
    if i % 2 == 0:
        total += i
print(total)

while True:
    try:
      umur = int(input("Masukkan umur: "))
      break
    except ValueError:
        print("Masukkan angka yang valid. Coba lagi.")
print(f"Umur: {umur}")