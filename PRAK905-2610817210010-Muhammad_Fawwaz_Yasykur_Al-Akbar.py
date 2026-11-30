n = int(input().strip())
stok = {}

for i in range(n):
    data = input().strip().split()
    nama = data[0]
    jumlah = int(data[1])
    stok[nama] = jumlah

m = int(input().strip())

for i in range(m):
    data = input().strip().split()
    nama = data[0]
    terjual = int(data[1])

    if nama not in stok:
        print(f"Barang {nama} tidak ada")
    elif stok[nama] < terjual:
        print(f"Stok {nama} tidak cukup")
    else:
        stok[nama] -= terjual
        print(f"Terjual {nama} {terjual}, sisa {stok[nama]}")

print(f"Stok akhir : {stok}")