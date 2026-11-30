daftar_awal = input().strip()
barang_tambah = input().strip()
barang_beli = input().strip()

daftar = daftar_awal.split(", ")
daftar.append(barang_tambah)

if barang_beli in daftar:
    daftar.remove(barang_beli)
else:
    print(f"{barang_beli} tidak ada di daftar")

print(f"Daftar belanja : {daftar}")
print(f"Jumlah barang : {len(daftar)}")