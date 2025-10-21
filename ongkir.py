# File: hitung_ongkir_rapid_send.py
# Program: Perhitungan Ongkir RapidSend

def hitung_ongkir(berat_kg, kota, asuransi=False):
    """
    Menghitung biaya ongkir berdasarkan kota, berat, dan opsi asuransi.
    """
    tarif_dasar = {
        "Jakarta": 10000,
        "Bandung": 12000,
        "Surabaya": 15000,
        "Yogyakarta": 13000
    }

    # Jika kota tidak ada dalam daftar tarif dasar
    if kota not in tarif_dasar:
        return "Kota tidak tersedia"

    # Hitung biaya dasar
    ongkir = tarif_dasar[kota] + 2000 * berat_kg

    # Tambahkan biaya asuransi jika dipilih
    if asuransi:
        ongkir += 3000

    return ongkir


# =======================
# Program Utama
# =======================
print("=== Layanan Kirim RapidSend ===")
print("Kota tersedia: Jakarta, Bandung, Surabaya, Yogyakarta\n")

# Input dari pengguna
kota_tujuan = input("Masukkan kota tujuan: ")
berat = float(input("Masukkan berat paket (kg): "))

# Pilihan asuransi
pilih_asuransi = input("Apakah ingin menggunakan asuransi? (y/n): ").lower()

# Konversi input asuransi ke boolean
pakai_asuransi = True if pilih_asuransi == "y" else False

# Hitung ongkir
hasil = hitung_ongkir(berat, kota_tujuan, asuransi=pakai_asuransi)

# Tampilkan hasil akhir
print("\n=== Rincian Ongkir ===")
print(f"Kota tujuan   : {kota_tujuan}")
print(f"Berat paket   : {berat} kg")
print(f"Asuransi      : {'Ya' if pakai_asuransi else 'Tidak'}")
print(f"Total ongkir  : {hasil}")
