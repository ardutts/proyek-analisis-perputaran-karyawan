import pandas as pd
from sqlalchemy import create_engine, text

# ===== PENGATURAN =====
# Nama file CSV kamu (pakai huruf r di depan agar jalur terbaca benar)
CSV_FILE = r'D:\DataKaryawan\WA_Fn-UseC_-HR-Employee-Attrition.csv'

# Koneksi ke MySQL
DB_USER = 'root'
DB_PASSWORD = ''  # isi kalau ada password MySQL kamu
DB_HOST = 'localhost'
DB_NAME = 'karyawan'
TABLE_NAME = 'hr_employee_attrition'
# =====================

print("📖 Membaca file CSV...")
# sep=';' = pemisah kolomnya adalah TITIK KOMA
df = pd.read_csv(CSV_FILE, sep=';')
print(f"✅ Berhasil membaca: {df.shape[0]} baris, {df.shape[1]} kolom")

print("\n🔍 Nama kolom yang ditemukan:")
for i, col in enumerate(df.columns, 1):
    print(f"   {i}. {col}")

# Buat koneksi ke database
connection_string = f'mysql+pymysql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}/{DB_NAME}'
engine = create_engine(connection_string)

print(f"\n💾 Menyimpan data ke tabel {TABLE_NAME}...")
# Masukkan data ke MySQL — if_exists='replace' = timpa tabel lama
df.to_sql(
    name=TABLE_NAME,
    con=engine,
    if_exists='replace',
    index=False
)

print(f"\n🎉 SELESAI! Data berhasil disimpan ke database.")
print(f"   Total data: {df.shape[0]} baris")

# Verifikasi: cek jumlah data yang masuk
with engine.connect() as conn:
    result = conn.execute(text(f"SELECT COUNT(*) AS total FROM {TABLE_NAME}"))
    for row in result:
        print(f"   Terverifikasi di database: {row.total} baris")
