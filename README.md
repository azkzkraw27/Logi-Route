# LogiRoute Engine - SmartLogistics Hub v1.0

Prototipe sistem komputasi manajemen pergudangan dan perutean distribusi berbasis **Command-Line Interface (CLI)** yang dibangun menggunakan Python. Proyek ini dikembangkan untuk memenuhi evaluasi *Project-Based Learning* pada mata kuliah **Algoritma dan Pemrograman (INF102)**, Program Studi Informatika, Universitas Jambi.

---

## 📋 Daftar Isi
- [Gambaran Umum Sistem](#gambaran-umum-sistem)
- [Arsitektur & Modul Algoritmik](#arsitektur--modul-algoritmik)
- [Struktur Berkas Proyek](#struktur-berkas-proyek)
- [Prasyarat & Cara Menjalankan](#prasyarat--cara-menjalankan)
- [Panduan Penggunaan Menu CLI](#panduan-penggunaan-menu-cli)
- [Ringkasan Kompleksitas Algoritma (Big-O)](#ringkasan-kompleksitas-algoritma-big-o)

---

## 📦 Gambaran Umum Sistem
**LogiRoute Engine** mensimulasikan alur operasional pusat distribusi *e-commerce* modern mulai dari penerimaan paket di *inbound dock*, validasi atribut dan kondisi fisik barang, pemetaan lokasi rak penyimpanan secara instan, penyortiran prioritas pengiriman, pencarian paket, hingga navigasi rute terpendek untuk armada *Automated Guided Vehicle* (AGV) dan patroli inspeksi lorong gudang.

---

## ⚙️ Arsitektur & Modul Algoritmik
Sistem ini mengintegrasikan **6 Modul Utama** sesuai spesifikasi proyek:

1. **Modul 1 — Alur Penerimaan & Validasi Paket (`registrasi_paket`)**
   - Membaca dataset awal dari `data_paket_gudang.csv` (100 entitas barang).
   - Validasi input ketat: pengecekan kondisi fisik (`Baik`/`Rusak`), berat paket (`> 0` kg), dan format tanggal kedaluwarsa (`YYYY-MM-DD`).
   - Pembangkitan nomor resi unik 5 digit (`resi_id`) secara otomatis.
   - Pengalihan otomatis paket berstatus `Rusak` ke zona/rak `RETUR`.

2. **Modul 2 — Struktur Data Custom Hash Table (`CustomHashTable`)**
   - Menggunakan ukuran array tetap prima **$M = 13$** untuk menekan pola pengelompokan indeks (*clustering*).
   - **Fungsi Hash Mandiri:** *Polynomial Rolling Hash* dengan basis prima $p = 31$:
     $$h(\text{key}) = \left(\sum_{i=0}^{k-1} \text{ord}(\text{key}[i]) \cdot 31^{k-1-i}\right) \bmod 13$$
   - **Collision Handling:** *Separate Chaining* menggunakan struktur `list` pada setiap *bucket* dengan operasi lengkap `insert()`, `search()`, `delete()`, dan `display_table()`.

3. **Modul 3 — Manajemen Prioritas & Pengurutan (Sorting)**
   - **Bubble Sort (`bubble_sort_berat`):** Mengurutkan paket berdasarkan berat (`berat_kg`) dari ringan ke terberat (*Ascending*) dengan optimasi *early-exit flag*.
   - **Selection Sort (`selection_sort_expired`):** Mengurutkan paket berdasarkan tanggal kedaluwarsa terdekat (*First Expired, First Out* / FEFO) untuk meminimalkan operasi penulisan memori.
   - **Quick Sort Rekursif (`quick_sort_resi`):** Mengurutkan data inventaris berdasarkan `resi_id` menggunakan paradigma *Divide and Conquer*.

4. **Modul 4 — Mesin Pencarian Paket (Searching)**
   - **Linear Search (`linear_search_nama`):** Pencarian sekuensial *case-insensitive* berbasis *substring* pada atribut `nama_barang` untuk data tidak terurut.
   - **Binary Search (`binary_search_resi`):** Pencarian logaritmik berdasarkan `resi_id` dengan mekanisme penjaga (`is_sorted_by_resi`) yang secara otomatis menjalankan *Quick Sort* apabila data belum dalam keadaan terurut.

5. **Modul 5 — Navigasi Lorong Gudang & Perutean Graf (BFS & DFS)**
   - Memodelkan 7 zona gudang (`A` hingga `G`) sebagai *Undirected Unweighted Graph* menggunakan struktur **Adjacency List**:
     - `A`: Dock Penerimaan (*Inbound Gate*)
     - `B`: Zona Sortir Cepat & Retur (`RETUR`)
     - `C`: Rak Aisle 1 — Elektronik & Peralatan (`R-1xx`)
     - `D`: Rak Aisle 2 — Fashion & Pangan (`R-2xx`)
     - `E`: Zona Cold Storage — Kosmetik & Kesehatan (`R-3xx`)
     - `F`: Area Pengepakan (*Packing Station*)
     - `G`: Dock Pengiriman (*Outbound Gate*)
   - **Breadth-First Search (`bfs_shortest_path`):** Menggunakan *Queue* (FIFO) untuk menemukan lintasan terpendek (*minimum hop*) dari `A` menuju rak/zona tujuan.
   - **Depth-First Search (`dfs_patrol_inspeksi`):** Menggunakan *Stack* (LIFO) untuk tur patroli inspeksi seluruh lorong gudang sekaligus memverifikasi apakah terdapat zona terisolasi.

6. **Modul 6 — Analisis Kompleksitas & Benchmark Empiris (`jalankan_benchmark_empiris`)**
   - Mengukur waktu eksekusi aktual (*runtime* dalam milidetik) seluruh algoritma pada dataset aktif menggunakan `time.perf_counter()`.

---

## 📁 Struktur Berkas Proyek
Pastikan seluruh berkas berikut berada dalam satu direktori yang sama:

```text
├── logiroute_engine.py                  # Kode sumber utama program CLI
├── data_paket_gudang.csv                # Dataset awal 100 entitas paket gudang
├── Laporan_Proyek_LogiRoute_Engine.docx # Laporan lengkap proyek (BAB I - V + Lampiran)
└── README.md                            # Dokumentasi proyek
```

---

## 🚀 Prasyarat & Cara Menjalankan

### Prasyarat
- **Python 3.8** atau versi lebih baru.
- Tidak memerlukan instalasi pustaka pihak ketiga (hanya menggunakan *Python Standard Library*: `csv`, `os`, `random`, `time`, `datetime`).

### Langkah Menjalankan Program
1. Buka terminal atau *Command Prompt* (CMD).
2. Arahkan direktori kerja ke folder tempat berkas proyek disimpan:
   ```bash
   cd path/to/folder-proyek
   ```
3. Jalankan program utama:
   ```bash
   python logiroute_engine.py
   ```
   *(atau gunakan `python3 logiroute_engine.py` pada macOS/Linux)*

---

## 🖥️ Panduan Penggunaan Menu CLI
Setelah program dijalankan, antarmuka menu utama berikut akan muncul:

```text
==========================================================
      LOGIROUTE ENGINE - SMARTLOGISTICS HUB v1.0
==========================================================
1. Registrasi Paket Baru (Modul 1: Validasi & Intake)
2. Tampilkan Status Custom Hash Table (Modul 2: Bucket & Kolisi)
3. Menu Sorting Inventaris (Modul 3: Bubble, Selection, Quick)
4. Menu Pencarian Paket (Modul 4: Linear & Binary Search)
5. Navigasi Jalur Terpendek AGV - BFS (Modul 5: Rute Optimal)
6. Tur Patroli Inspeksi Lorong - DFS (Modul 5: Penelusuran Penuh)
7. Jalankan Uji Kinerja Empiris Runtime (Modul 6: Benchmark)
8. Muat Data Sampel CSV / Reset Data
0. Keluar dari Sistem
==========================================================
```

---

## 📊 Ringkasan Kompleksitas Algoritma (Big-O)

| Algoritma / Struktur Data | Best Case | Average Case | Worst Case | Space Complexity |
| :--- | :---: | :---: | :---: | :---: |
| **Bubble Sort** (Berat Paket) | $O(N)$ | $O(N^2)$ | $O(N^2)$ | $O(1)$ |
| **Selection Sort** (Tanggal Expired) | $O(N^2)$ | $O(N^2)$ | $O(N^2)$ | $O(1)$ |
| **Quick Sort** (Tracking/Resi ID) | $O(N \log N)$ | $O(N \log N)$ | $O(N^2)$ | $O(\log N)$ |
| **Linear Search** (Nama Barang) | $O(1)$ | $O(N)$ | $O(N)$ | $O(1)$ |
| **Binary Search** (Tracking/Resi ID) | $O(1)$ | $O(\log N)$ | $O(\log N)$ | $O(1)$ |
| **Custom Hash Table** (Pemetaan Rak) | $O(1)$ | $O(1 + \alpha)$ | $O(N)$ | $O(N + M)$ |
| **Graf BFS & DFS** (Navigasi Lorong) | $O(1)$ | $O(V + E)$ | $O(V + E)$ | $O(V)$ |
