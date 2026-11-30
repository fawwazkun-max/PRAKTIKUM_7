nilai_input = input().strip()
nilai = list(map(int, nilai_input.split()))
nilai.sort()

tertinggi = max(nilai)
terendah = min(nilai)
rata_rata = sum(nilai) / len(nilai)

print(f"Nilai urut : {nilai}")
print(f"Tertinggi : {tertinggi}")
print(f"Terendah : {terendah}")
print(f"Rata-rata : {rata_rata:.2f}")