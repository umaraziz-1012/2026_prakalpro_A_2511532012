n = int(input("Banyak Contributor :"))
setoran = {}

for _ in range(n):
    bagian = input().split()
    nama = bagian[0]
    nominal = int(bagian[1])

    if nama in setoran:
        setoran[nama] += nominal
    else:
        setoran[nama] = nominal

print()
nama_awal = ""
nominal_tertinggi = -1
total_kas = 0

for nama, total in setoran.items():
    print(f"{nama}: {total}")
    total_kas += total

    if total > nominal_tertinggi:
        nominal_tertinggi = total
        nama_awal = nama

print(f"Total cash: {total_kas}")
print(f"Top contributor: {nama_awal} ({nominal_tertinggi})")