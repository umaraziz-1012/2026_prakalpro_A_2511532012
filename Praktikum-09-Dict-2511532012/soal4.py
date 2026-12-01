absen = set(input().split())
kelas = set(absen)
kumpul = set(input().split())

jumlah_kumpul = len(kumpul)
belum = absen - kumpul
belum_kumpul = len(belum)

print(f"Submitted {jumlah_kumpul} Student")
print(f"Not submitted {belum_kumpul} Student")

for nomor in kelas:
    if nomor not in kumpul:
        print(nomor)