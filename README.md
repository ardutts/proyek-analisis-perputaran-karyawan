# 📊 Data Analysis Perputaran Karyawan — Proyek Data Analytics

> **👤 Nama:** [Aryaduta Satria]
> **📅 Tanggal Penyelesaian:** 2 Desember 2026
> **🔧 Alat yang Digunakan:** Python · MySQL · Power BI Desktop

---

## 📌 Tentang Proyek

Perputaran karyawan yang tinggi dapat menimbulkan biaya tambahan bagi perusahaan, seperti biaya rekrutmen, pelatihan karyawan baru, serta penurunan produktivitas. Proyek ini bertujuan untuk menganalisis faktor-faktor yang memengaruhi pengunduran diri karyawan, mengidentifikasi kelompok yang paling berisiko keluar, dan memberikan rekomendasi yang dapat membantu manajemen perusahaan dalam mengambil kebijakan SDM.

---

## 📖 Tentang Kumpulan Data

Data yang digunakan dalam proyek ini berasal dari **IBM HR Analytics Employee Attrition & Performance**, sebuah kumpulan data fiktif yang dibuat oleh ilmuwan data IBM dan tersedia secara publik di Kaggle. Dataset ini berisi informasi lengkap mengenai profil karyawan, termasuk latar belakang pendidikan, jabatan, pendapatan, kepuasan kerja, serta status pengunduran diri.

Beberapa kolom dalam dataset menggunakan sistem penomoran, berikut penjelasannya:

| Variabel | Kode & Arti |
|---|---|
| 🎓 **Pendidikan** | 1 = Di bawah Perguruan Tinggi · 2 = Perguruan Tinggi · 3 = Sarjana · 4 = Magister · 5 = Doktor |
| 🏠 **Kepuasan Lingkungan** | 1 = Rendah · 2 = Sedang · 3 = Tinggi · 4 = Sangat Tinggi |
| 💼 **Keterlibatan Kerja** | 1 = Rendah · 2 = Sedang · 3 = Tinggi · 4 = Sangat Tinggi |
| 😊 **Kepuasan Kerja** | 1 = Rendah · 2 = Sedang · 3 = Tinggi · 4 = Sangat Tinggi |
| ⭐ **Peringkat Kinerja** | 1 = Rendah · 2 = Baik · 3 = Sangat Baik · 4 = Luar Biasa |
| 🤝 **Kepuasan Hubungan** | 1 = Rendah · 2 = Sedang · 3 = Tinggi · 4 = Sangat Tinggi |
| ⚖️ **Keseimbangan Kehidupan Kerja** | 1 = Buruk · 2 = Baik · 3 = Lebih Baik · 4 = Terbaik |

- **Total Data:** 1.470 baris
- **Jumlah Kolom:** 35 kolom
- **Sumber:** https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset

---

## 🛠️ Alur Kerja

### 1. Penyiapan Data
- Mengunduh file CSV dari Kaggle
- Memahami struktur dan makna setiap kolom
- Menyiapkan tabel di database MySQL

### 2. Impor Data ke Database
- Menulis skrip Python menggunakan pustaka Pandas untuk membaca file CSV
- Mengimpor data ke dalam tabel MySQL secara otomatis
- Memverifikasi bahwa 1.470 baris data telah tersimpan dengan benar

### 3. Analisis dengan SQL
Menjalankan kueri untuk menjawab pertanyaan bisnis, antara lain:
- Berapa persentase karyawan yang mengundurkan diri?
- Bagaimana pola pengunduran diri berdasarkan departemen, usia, dan jabatan?
- Apakah ada hubungan antara tingkat pendidikan dengan pendapatan dan tingkat pengunduran diri?
- Bagaimana rincian jarak dari rumah berdasarkan peran pekerjaan dan keputusan untuk keluar?

### 4. Perhitungan Ukuran (DAX)
Membuat ukuran kustom di Power BI untuk perhitungan yang lebih presisi:
- `Total Karyawan` — menghitung jumlah keseluruhan data
- `Karyawan Keluar` — menghitung jumlah karyawan yang mengundurkan diri
- `Tingkat Perputaran %` — persentase karyawan yang keluar
- `Rata Gaji Bulanan` — rata-rata pendapatan bulanan karyawan

### 5. Visualisasi & Dashboard Interaktif
Menyusun dashboard di Power BI Desktop yang menampilkan:
- **KPI Utama:** Total Karyawan, Jumlah yang Keluar, Tingkat Perputaran, Rata Gaji Bulanan
- **Grafik Perputaran per Departemen** — membandingkan jumlah yang tetap vs yang keluar di setiap departemen
- **Grafik Sebaran Usia** — melihat kelompok usia mana yang paling banyak keluar
- **Grafik Perputaran per Jabatan** — mengidentifikasi posisi dengan risiko tertinggi
- **Filter Interaktif** — memungkinkan melihat data berdasarkan kategori tertentu

### 6. Penulisan Laporan & Rekomendasi
Menyusun temuan analisis, kesimpulan, dan usulan perbaikan untuk manajemen perusahaan.

---

## 📊 Ringkasan Hasil Analisis

| Metrik | Nilai |
|---|---|
| Total Karyawan | 1.470 orang |
| Karyawan yang Mengundurkan Diri | 237 orang |
| Tingkat Perputaran | 16,12% |
| Rata-rata Pendapatan Bulanan | Rp 6.505 |

### 🔍 Temuan Utama
- **Departemen Penjualan** memiliki tingkat perputaran tertinggi dibandingkan departemen lain
- **Posisi Staf Penjualan dan Perwakilan Penjualan** menjadi jabatan dengan angka keluar tertinggi
- **Karyawan usia 20–30 tahun** menunjukkan tren pengunduran diri yang lebih tinggi dibanding kelompok usia lain
- Semakin jauh jarak dari rumah, kecenderungan untuk keluar juga meningkat
- Tingkat pendidikan berbanding lurus dengan pendapatan, namun tidak selalu diikuti dengan tingkat kepuasan kerja yang setara

### 💡 Rekomendasi
1. 📈 Tinjau ulang struktur gaji dan kesejahteraan, terutama di posisi dengan perputaran tinggi
2. 🧭 Buat jalur pengembangan karir yang jelas untuk karyawan muda
3. ⚖️ Evaluasi beban kerja dan lingkungan kerja di Departemen Penjualan
4. 🏠 Pertimbangkan opsi kerja jarak jauh atau tunjangan transportasi bagi karyawan yang tinggal jauh
5. 🤝 Lakukan wawancara keluar untuk memahami alasan pengunduran diri secara lebih mendalam

---

## 📂 Struktur File Proyek

