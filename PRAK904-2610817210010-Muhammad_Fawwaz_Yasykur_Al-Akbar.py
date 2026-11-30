n = int(input().strip())
stok = {}

for i in range(n):
    data = input().strip().split()
    nama = data[0]
    jumlah = int(data[1])
    stok[nama] = jumlah

cari = input().strip()

for nama, jumlah in stok.items():
    print(f"{nama} : {jumlah}")

if cari in stok:
    print(f"Stok {cari} saat ini : {stok[cari]}")
else:
    print(f"Barang {cari} tidak ada di gudang")