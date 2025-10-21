import csv
import json
import logging
from pathlib import Path

# === Konfigurasi Logging ===
LOG_FILE = "calc.log"
logging.basicConfig(
    level=logging.INFO,
    filename=LOG_FILE,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logging.info("Program rekap presensi dimulai.")

# === Persiapan Folder Data ===
DATA_FOLDER = Path("data")
try:
    DATA_FOLDER.mkdir(exist_ok=True)
    logging.info("Folder 'data' sudah dipastikan ada.")
except Exception as e:
    logging.error("Gagal membuat folder 'data': %s", e)
    print("ERROR: Gagal menyiapkan folder. Lihat log untuk detail.")
    exit()

# === Data Presensi ===
presensi_data = [
    {"nim": "A01", "nama": "Ani", "hadir_uts": 1},
    {"nim": "A02", "nama": "Budi", "hadir_uts": 1},
    {"nim": "A03", "nama": "Caca", "hadir_uts": 0},   # diperbaiki
    {"nim": "A04", "nama": "Didi", "hadir_uts": 1},
]

# === Menulis ke presensi.csv ===
CSV_PATH = DATA_FOLDER / "presensi.csv"
try:
    with CSV_PATH.open("w", encoding="utf-8", newline="") as f:
        fieldnames = ["nim", "nama", "hadir_uts"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(presensi_data)

    logging.info("Sukses menulis file presensi.csv.")
    print("-> Sukses menulis presensi.csv.")
except Exception as e:
    logging.error("Gagal menulis presensi.csv: %s", e)
    print("ERROR: Gagal menulis data presensi. Lihat log.")

# === Membaca CSV dan Menulis ringkasan.json ===
JSON_PATH = DATA_FOLDER / "ringkasan.json"
try:
    with CSV_PATH.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        total_mhs = 0
        total_hadir = 0

        for row in reader:
            total_mhs += 1
            try:
                if int(row.get("hadir_uts", 0)) == 1:
                    total_hadir += 1
            except ValueError:
                logging.warning("Nilai hadir_uts tidak valid untuk NIM %s. Diabaikan.", row.get("nim"))

        persentase_hadir = (total_hadir / total_mhs) * 100 if total_mhs > 0 else 0

        ringkasan = {
            "total_mahasiswa": total_mhs,
            "total_hadir_uts": total_hadir,
            "persentase_hadir": round(persentase_hadir, 2)
        }

    JSON_PATH.write_text(json.dumps(ringkasan, indent=2), encoding="utf-8")
    logging.info("Sukses memproses CSV dan menulis ringkasan.json.")
    print("-> Sukses menulis ringkasan.json.")
    print(f"Ringkasan: Total {total_mhs} Mhs, Hadir {total_hadir} ({ringkasan['persentase_hadir']}%)")

except FileNotFoundError:
    logging.error("File CSV tidak ditemukan saat pembacaan.")
    print("ERROR: File presensi.csv tidak ditemukan. Lihat log.")
except Exception as e:
    logging.error("Terjadi error tak terduga saat memproses: %s", e)
    print("ERROR: Terjadi kesalahan saat memproses data. Lihat log.")
finally:
    print("\nProgram rekap presensi selesai.")
