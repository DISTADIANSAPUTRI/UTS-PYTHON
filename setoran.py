# Meminta input dari pengguna
setoran1 = int(input("Masukkan setoran minggu ke-1: "))
setoran2 = int(input("Masukkan setoran minggu ke-2: "))
setoran3 = int(input("Masukkan setoran minggu ke-3: "))

# Periksa apakah ada input tidak valid
if setoran1 <= 0 or setoran2 <= 0 or setoran3 <= 0:
    print("Input tidak valid")
else:
    # Hitung total setoran
    total = setoran1 + setoran2 + setoran3
    print("Total setoran:", total)

    # Tentukan kategori total setoran
    if total < 300000:
        print("Kategori: Rendah")
    elif total < 600000:
        print("Kategori: Sedang")
    else:
        print("Kategori: Tinggi")
