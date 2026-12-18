# Misi Tahap 1 — Google Sheets (Orientasi & Intuisi Data)

Tujuan tahap ini adalah membiasakan diri membaca struktur tabel transaksi, memastikan data bersih sebelum dihitung, lalu latihan rumus agregasi dan **Pivot Table** secara visual sebelum masuk ke `pandas` di VS Code.

- **File yang digunakan:** `data/processed/coffee_shop_sales_jan2023.csv`
- **Jumlah data:** 17.314 baris transaksi (khusus bulan **Januari 2023**, diambil dari dataset penuh 149.116 baris supaya browser tetap ringan dan responsif).
- **Aturan main:** Tahap ini **100% bebas Python**—cukup pakai Google Sheets di browser.

---

## Peta Kolom Dataset Asli (`A` – `K`)

| Kolom | Nama Kolom | Tipe Data | Contoh Isi |
| :---: | :--- | :--- | :--- |
| `A` | `transaction_id` | Integer | `1` |
| `B` | `transaction_date` | Date (`M/D/YY`) | `1/1/23` |
| `C` | `transaction_time` | Time (`H:MM:SS`) | `7:06:11` |
| `D` | `transaction_qty` | Integer | `2` |
| `E` | `store_id` | Integer | `5` |
| `F` | `store_location` | Text | `Lower Manhattan` |
| `G` | `product_id` | Integer | `32` |
| `H` | `unit_price` | Decimal / Currency | `3` |
| `I` | `product_category` | Text | `Coffee` |
| `J` | `product_type` | Text | `Gourmet brewed coffee` |
| `K` | `product_detail` | Text | `Ethiopia Rg` |

---

## Langkah 1: Impor Data & Atur Locale (Wajib Cek!)

1. Buka [Google Sheets](https://sheets.google.com) dan buat spreadsheet baru (beri nama misalnya `Coffee Shop Sales - Jan 2023`).
2. **PENTING — Ubah Locale sebelum/saat impor:**
   - Buka menu **File → Settings** (*File → Setelan*).
   - Pada bagian **Locale**, pilih **United States**, lalu klik **Save settings**.
   - *Kenapa wajib?* Format tanggal di file CSV ini adalah **`M/D/YY`** (bulan/tanggal/tahun), misalnya `1/2/23` = **2 Januari 2023** dan `1/31/23` = **31 Januari 2023**. Jika Locale masih Indonesia (`D/M/YYYY`), `1/2/23` akan salah terbaca sebagai 1 Februari dan tanggal setelah hari ke-12 (`1/31/23`) tidak akan terbaca sebagai tanggal!
3. Impor file: klik **File → Import → Upload**, lalu pilih `data/processed/coffee_shop_sales_jan2023.csv`.
   - *Import location:* **Replace spreadsheet** (atau **Replace current sheet**).
   - *Separator type:* **Comma**.
   - *Convert text to numbers, dates, and formulas:* **Yes** (centang).
4. **Cek cepat setelah impor:**
   - Pastikan baris header ada di baris 1, dan baris data terakhir ada di **baris 17315** (`17.314` baris data).
   - Periksa kolom `B` (`transaction_date`): tanggal asli di Sheets secara default **rata kanan** (jika masih rata kiri, berarti dianggap teks—cek ulang Locale).
   - Ubah nama tab sheet pertama menjadi `Transactions_Jan2023`.

---

## Langkah 2: Inspeksi & Validasi Data Dasar

Lakukan pemeriksaan awal sebelum mulai menghitung metrik apa pun:

1. **Bekukan baris judul:** Klik baris `1` → **View → Freeze → 1 row**.
2. **Aktifkan Filter:** Pilih sel `A1` → **Data → Create a filter**.
3. Cek lewat tombol dropdown filter pada kolom berikut:
   - Kolom `F` (`store_location`): pastikan hanya ada 3 cabang (`Astoria`, `Hell's Kitchen`, `Lower Manhattan`).
   - Kolom `D` (`transaction_qty`) dan `H` (`unit_price`): cek apakah ada nilai kosong (*Blanks*), `0`, atau angka negatif.
   - Kolom `I` (`product_category`): lihat daftar kategori unik dan pastikan tidak ada typo huruf besar/kecil.
4. **Cek duplikat (tanpa mengubah data secara sembarangan):**
   - Uji coba lewat **Data → Data cleanup → Remove duplicates** (centang *Data has header row*, pilih *Select all*) atau cukup cek apakah `COUNTA(A2:A17315)` sama dengan `COUNTUNIQUE(A2:A17315)`.

---

## Langkah 3: Buat Kolom Turunan (*Feature Engineering*)

Tambahkan 3 kolom baru di sebelah kanan kolom `K` (baris `1` diisi nama header, lalu isi rumus di baris `2` dan salin ke bawah sampai baris `17315` — tip cepat: klik kotak kecil di pojok kanan bawah sel `L2` lalu *double-click*):

| Kolom | Header (Baris 1) | Rumus di Baris 2 | Keterangan |
| :---: | :--- | :--- | :--- |
| `L` | `revenue` | `=D2*H2` | Total omzet baris (`transaction_qty * unit_price`) |
| `M` | `hour` | `=HOUR(C2)` | Jam transaksi (`0`–`23`) |
| `N` | `day_of_week` | `=TEXT(B2, "ddd")` | Nama hari singkat (`Sun`, `Mon`, ..., `Sat`) |

> **Tip format:** Format kolom `L` (`revenue`) dan `H` (`unit_price`) sebagai Currency (`$#,##0.00`) supaya lebih enak dibaca.

---

## Langkah 4: Latihan Rumus Agregasi (`SUMIFS`, `COUNTIFS`, `AVERAGEIFS`)

Buat sheet baru bernama `Summary_Formulas`. Susun tabel ringkasan kecil untuk melatih rumus kondisi:

1. **Ringkasan per Cabang** (buat daftar 3 nama cabang di kolom `A`: `Astoria`, `Hell's Kitchen`, `Lower Manhattan`):
   - **Total Revenue:** `=SUMIFS(Transactions_Jan2023!$L$2:$L$17315, Transactions_Jan2023!$F$2:$F$17315, A2)`
   - **Total Item Terjual:** `=SUMIFS(Transactions_Jan2023!$D$2:$D$17315, Transactions_Jan2023!$F$2:$F$17315, A2)`
   - **Jumlah Baris Transaksi:** `=COUNTIFS(Transactions_Jan2023!$F$2:$F$17315, A2)`
   - **Rata-rata Revenue per Baris:** `=AVERAGEIFS(Transactions_Jan2023!$L$2:$L$17315, Transactions_Jan2023!$F$2:$F$17315, A2)`
2. **Ringkasan per Kategori Produk** (misal `Coffee`, `Tea`, `Bakery`, `Drinking Chocolate`, `Flavours`, `Coffee beans`, `Loose Tea`, `Branded`, `Packaged Chocolate`):
   - Hitung **Total Revenue** dan **Total Item Terjual** masing-masing kategori menggunakan `SUMIFS` pada kolom `I` (`product_category`).

---

## Langkah 5: Misi 3 Pivot Table & Grafik Dasar

Kembali ke sheet `Transactions_Jan2023`, blok seluruh data (`A1:N17315`), lalu klik **Insert → Pivot table** (*New sheet* untuk masing-masing atau letakkan bersebelahan dengan rapi):

1. **Pivot 1 — Performa Cabang (`store_location`)**
   - *Rows:* `store_location`
   - *Values:* `revenue` (Summarize by **SUM**), `transaction_qty` (Summarize by **SUM**)
   - *Grafik:* Buat **Column Chart** (atau Bar Chart) membandingkan omzet tiap cabang.
2. **Pivot 2 — Pola Jam Tersibuk (`hour`)**
   - *Rows:* `hour` (urutkan *Ascending*)
   - *Values:* `transaction_id` (Summarize by **COUNTA**), `revenue` (Summarize by **SUM**)
   - *Grafik:* Buat **Column Chart** atau **Line Chart** untuk melihat jam ramai vs jam sepi.
3. **Pivot 3 — Kategori & Tipe Produk Terlaris**
   - *Rows:* `product_category`, lalu tambahkan `product_type`
   - *Values:* `transaction_qty` (**SUM**), `revenue` (**SUM**) — urutkan *Descending* berdasarkan `SUM of revenue`.
   - *Grafik:* Buat **Bar Chart** top kategori penyumbang omzet terbesar.

---

## Langkah 6: Catatan Angka Januari (Untuk Dicocokkan di `pandas`)

Setelah selesai, isi tabel berikut sebagai **patokan verifikasi** saat kamu masuk ke Tahap 2 (`notebooks/01_coffee_shop_eda.ipynb`):

| Metrik Januari 2023 | Hasil Google Sheets Kamu |
| :--- | :--- |
| Jumlah baris transaksi | `17.314` *(cek apakah cocok)* |
| Total Revenue (Jan 2023) | `[Isi hasilmu]` |
| Total Unit Terjual (Jan 2023) | `[Isi hasilmu]` |
| Cabang dengan Revenue Tertinggi (Jan 2023) | `[Isi hasilmu]` |
| Jam Tersibuk berdasarkan jumlah transaksi (Jan 2023) | `[Isi hasilmu]` |

> **Refleksi singkat sebelum lanjut ke Tahap 2:** Perhatikan bagaimana menyalin rumus untuk 17 ribu baris dan mengatur 3 Pivot Table secara manual mulai terasa memakan waktu—apalagi kalau bulan depan datang data Februari sampai Juni. Di Tahap 2, kita akan melihat bagaimana `pandas` mengerjakan seluruh **149.116 baris** (6 bulan penuh) dalam hitungan detik!
