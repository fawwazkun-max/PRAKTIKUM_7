n = int(input().strip())
daftar_kota = []

for i in range(n):
    data = input().strip().split()
    nama = data[0]
    lintang = float(data[1])
    bujur = float(data[2])
    kota = (nama, lintang, bujur)
    daftar_kota.append(kota)

for kota in daftar_kota:
    print(f"{kota[0]} : lintang {kota[1]}, bujur {kota[2]}")

print(f"Tujuan pertama : {daftar_kota[0]}")