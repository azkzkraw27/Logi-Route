import csv
import os
import random
import time
from datetime import datetime


# ==============================================================================
# MODUL 2: STRUKTUR DATA CUSTOM HASH TABLE (PEMETAAN RAK INVENTARIS)
# ==============================================================================
class CustomHashTable:

    def __init__(self, size=13):
        self.size = size
        self.buckets = [[] for _ in range(self.size)]
        self.count = 0

    def hash_function(self, key):

        key_str = str(key).strip()
        hash_val = 0
        prime = 31
        for char in key_str:
            hash_val = (hash_val * prime + ord(char)) % self.size
        return hash_val

    def insert(self, key, data_paket):
        """Menyisipkan atau memperbarui pasangan (key, data_paket) ke bucket."""
        index = self.hash_function(key)
        bucket = self.buckets[index]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, data_paket)
                return index
        bucket.append((key, data_paket))
        self.count += 1
        return index

    def search(self, key):
        """Mencari data paket berdasarkan key dalam kompleksitas rata-rata O(1)."""
        index = self.hash_function(key)
        bucket = self.buckets[index]
        for existing_key, data_paket in bucket:
            if existing_key == key:
                return data_paket, index
        return None, index

    def delete(self, key):
        """Menghapus entri paket berdasarkan key dan memperbarui jumlah elemen."""
        index = self.hash_function(key)
        bucket = self.buckets[index]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self.count -= 1
                return True
        return False

    def display_table(self, max_items_per_bucket=4):
        """Menampilkan distribusi seluruh slot bucket beserta status collision."""
        print("\n" + "=" * 78)
        print(f"STATUS CUSTOM HASH TABLE (Ukuran M = {self.size} | Total Item = {self.count})")
        print(f"Load Factor (alpha = N/M) = {self.count / self.size:.2f}")
        print("=" * 78)
        collision_buckets = 0
        for idx in range(self.size):
            bucket = self.buckets[idx]
            n_items = len(bucket)
            if n_items > 1:
                collision_buckets += 1
                status = f"[COLLISION: {n_items} item]"
            elif n_items == 1:
                status = "[OK: 1 item]"
            else:
                status = "[KOSONG]"

            preview = [
                f"{k}->{v['rak_tujuan']}" for k, v in bucket[:max_items_per_bucket]
            ]
            if n_items > max_items_per_bucket:
                preview.append(f"... (+{n_items - max_items_per_bucket} lainnya)")
            isi_str = " -> ".join(preview) if preview else "-"
            print(f"Bucket [{idx:02d}] {status:<22} : {isi_str}")
        print("-" * 78)
        print(f"Total Bucket Mengalami Collision: {collision_buckets} dari {self.size} bucket")
        print("=" * 78)


# ==============================================================================
# MODUL 3: ALGORITMA SORTING (BUBBLE SORT, SELECTION SORT, QUICK SORT)
# ==============================================================================
def bubble_sort_berat(data_list):
    """
    Mengurutkan paket berdasarkan berat_kg dari ringan ke terberat (Ascending)
    menggunakan Bubble Sort dengan optimasi flag pertukaran.
    """
    arr = [item.copy() for item in data_list]
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j]["berat_kg"] > arr[j + 1]["berat_kg"]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


def selection_sort_expired(data_list):
    """
    Mengurutkan paket berdasarkan expired_date terdekat (FEFO/FIFO)
    menggunakan Selection Sort untuk meminimalkan jumlah pertukaran memori.
    """
    arr = [item.copy() for item in data_list]
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j]["expired_date"] < arr[min_idx]["expired_date"]:
                min_idx = j
        if min_idx != i:
            arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def quick_sort_resi(data_list):
    """
    Mengurutkan data inventaris berdasarkan resi_id (Ascending) secara rekursif
    menggunakan paradigma Divide and Conquer (Quick Sort).
    """
    if len(data_list) <= 1:
        return [item.copy() for item in data_list]

    pivot = data_list[len(data_list) // 2]["resi_id"]
    left = [x for x in data_list if x["resi_id"] < pivot]
    middle = [x.copy() for x in data_list if x["resi_id"] == pivot]
    right = [x for x in data_list if x["resi_id"] > pivot]

    return quick_sort_resi(left) + middle + quick_sort_resi(right)


# ==============================================================================
# MODUL 4: MESIN PENCARIAN PAKET (LINEAR SEARCH & BINARY SEARCH)
# ==============================================================================
def linear_search_nama(data_list, keyword):
    """
    Mencari paket berdasarkan kecocokan parsial (substring) nama_barang
    pada kumpulan data yang belum terurut secara sekuensial O(N).
    """
    keyword_lower = keyword.strip().lower()
    hasil = []
    langkah = 0
    for paket in data_list:
        langkah += 1
        if keyword_lower in paket["nama_barang"].lower():
            hasil.append(paket)
    return hasil, langkah


def is_sorted_by_resi(data_list):
    """Memvalidasi apakah list inventaris sudah terurut ascending pada resi_id."""
    for i in range(len(data_list) - 1):
        if data_list[i]["resi_id"] > data_list[i + 1]["resi_id"]:
            return False
    return True


def binary_search_resi(data_list, target_resi):
    """
    Mencari paket berdasarkan resi_id menggunakan Binary Search O(log N).
    Memvalidasi prasyarat keterurutan data terlebih dahulu.
    """
    auto_sorted = False
    working_data = data_list
    if not is_sorted_by_resi(working_data):
        working_data = quick_sort_resi(working_data)
        auto_sorted = True

    low = 0
    high = len(working_data) - 1
    langkah = 0

    while low <= high:
        langkah += 1
        mid = (low + high) // 2
        mid_val = working_data[mid]["resi_id"]
        if mid_val == target_resi:
            return working_data[mid], langkah, auto_sorted, working_data
        elif mid_val < target_resi:
            low = mid + 1
        else:
            high = mid - 1

    return None, langkah, auto_sorted, working_data


# ==============================================================================
# MODUL 5: NAVIGASI LORONG GUDANG & PERUTEAN GRAF (BFS & DFS)
# ==============================================================================
ZONA_DESKRIPSI = {
    "A": "Dock Penerimaan (Inbound Gate)",
    "B": "Zona Sortir Cepat & Retur",
    "C": "Rak Aisle 1 (Elektronik & Peralatan)",
    "D": "Rak Aisle 2 (Fashion & Pangan)",
    "E": "Zona Cold Storage (Kosmetik & Kesehatan)",
    "F": "Area Pengepakan (Packing Station)",
    "G": "Dock Pengiriman (Outbound Gate)",
}

GUDANG_GRAPH = {
    "A": ["B", "C"],
    "B": ["A", "C", "D", "E"],
    "C": ["A", "B", "D"],
    "D": ["B", "C", "F"],
    "E": ["B", "F"],
    "F": ["D", "E", "G"],
    "G": ["F"],
}


def petakan_rak_ke_zona(rak_tujuan):
    """Mengonversi kode rak tujuan (misal R-101, R-204, R-301, RETUR) ke Node Zona."""
    rak = str(rak_tujuan).strip().upper()
    if rak == "RETUR":
        return "B"
    if rak.startswith("R-1"):
        return "C"
    if rak.startswith("R-2"):
        return "D"
    if rak.startswith("R-3"):
        return "E"
    return "F"


def bfs_shortest_path(graph, start, goal):
    """
    Menemukan lintasan terpendek (minimum hop) pada graf unweighted
    menggunakan struktur data Queue (FIFO).
    """
    if start not in graph or goal not in graph:
        return None
    if start == goal:
        return [start]

    visited = {start}
    queue = [[start]]  # Antrean menyimpan jalur kandidat

    while queue:
        path = queue.pop(0)  # Dequeue dari depan (FIFO)
        node = path[-1]

        for neighbor in graph[node]:
            if neighbor not in visited:
                new_path = path + [neighbor]
                if neighbor == goal:
                    return new_path
                visited.add(neighbor)
                queue.append(new_path)  # Enqueue ke belakang
    return None


def dfs_patrol_inspeksi(graph, start="A"):
    """
    Menelusuri seluruh zona gudang secara mendalam (Depth-First Search)
    menggunakan Stack (LIFO) dan memverifikasi konektivitas seluruh node.
    """
    visited = []
    stack = [start]

    while stack:
        node = stack.pop()  # Pop dari puncak stack (LIFO)
        if node not in visited:
            visited.append(node)
            for neighbor in reversed(graph[node]):
                if neighbor not in visited:
                    stack.append(neighbor)

    semua_node = set(graph.keys())
    terisolasi = list(semua_node - set(visited))
    return visited, terisolasi


# ==============================================================================
# MODUL 1: ALUR PENERIMAAN PAKET, VALIDASI & MANAJEMEN DATA CSV
# ==============================================================================
def tentukan_rak_otomatis(kategori, kondisi, jumlah_paket):
    """Menentukan nomor rak tujuan berdasarkan kondisi fisik dan kategori barang."""
    if kondisi.lower() != "baik":
        return "RETUR"
    kat = kategori.strip().lower()
    nomor = (jumlah_paket % 15) + 1
    if kat in ("elektronik", "peralatan"):
        return f"R-{100 + nomor}"
    elif kat in ("fashion", "pangan"):
        return f"R-{200 + nomor}"
    else:
        return f"R-{300 + nomor}"


def generate_unique_resi(existing_data):
    """Menghasilkan nomor resi integer 5 digit yang dijamin unik."""
    existing_ids = {item["resi_id"] for item in existing_data}
    while True:
        candidate = random.randint(10000, 99999)
        if candidate not in existing_ids:
            return candidate


def validasi_tanggal(tanggal_str):
    """Memvalidasi string tanggal sesuai format baku YYYY-MM-DD."""
    try:
        datetime.strptime(tanggal_str.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False


def registrasi_paket(inventaris, hash_table, nama_barang=None, kategori=None,
                     berat_input=None, expired_date=None, kondisi=None):
    """
    Modul 1: Menerima input paket baru, memvalidasi kondisi fisik & atribut,
    membangkitkan Resi ID unik, memetakan ke Hash Table, dan menyimpan paket.
    """
    interactive = nama_barang is None
    if interactive:
        print("\n--- FORMULIR REGISTRASI PAKET BARU (MODUL 1) ---")
        kondisi = input("Kondisi Fisik Paket (Baik / Rusak) : ").strip().capitalize()
        nama_barang = input("Nama Barang                        : ").strip()
        kategori = input("Kategori (Elektronik/Pangan/Fashion/Kosmetik/Kesehatan): ").strip().capitalize()
        berat_input = input("Berat Paket (kg)                   : ").strip()
        expired_date = input("Tanggal Kedaluwarsa (YYYY-MM-DD)   : ").strip()

    # 1. Validasi keberadaan input teks
    if not nama_barang or not kategori:
        return False, "GAGAL: Nama barang dan kategori tidak boleh kosong.", None

    # 2. Validasi kondisi fisik paket
    if kondisi.capitalize() not in ("Baik", "Rusak"):
        return False, "GAGAL: Status kondisi harus 'Baik' atau 'Rusak'.", None
    kondisi = kondisi.capitalize()

    # 3. Validasi berat numerik > 0
    try:
        berat_kg = float(berat_input)
        if berat_kg <= 0:
            return False, "GAGAL: Berat paket harus lebih besar dari 0 kg.", None
    except (ValueError, TypeError):
        return False, "GAGAL: Format berat paket harus berupa angka valid.", None

    # 4. Validasi format tanggal kedaluwarsa YYYY-MM-DD
    if not validasi_tanggal(expired_date):
        return False, "GAGAL: Format tanggal harus YYYY-MM-DD (contoh: 2027-05-15).", None

    # 5. Generate Resi ID 5 digit unik & Kode Barang
    resi_id = generate_unique_resi(inventaris)
    kode_barang = f"PKG-{len(inventaris) + 1:02d}"
    rak_tujuan = tentukan_rak_otomatis(kategori, kondisi, len(inventaris))

    paket_baru = {
        "resi_id": resi_id,
        "kode_barang": kode_barang,
        "nama_barang": nama_barang,
        "kategori": kategori,
        "berat_kg": round(berat_kg, 2),
        "expired_date": expired_date.strip(),
        "kondisi": kondisi,
        "rak_tujuan": rak_tujuan,
    }

    # 6. Simpan ke daftar inventaris & Custom Hash Table
    inventaris.append(paket_baru)
    bucket_idx = hash_table.insert(kode_barang, paket_baru)

    pesan = (
        f"BERHASIL: Paket '{nama_barang}' terdaftar dengan Resi #{resi_id} "
        f"({kode_barang}) -> Rak {rak_tujuan} [Bucket Hash #{bucket_idx:02d}]."
    )
    return True, pesan, paket_baru


def muat_data_csv(filepath="data_paket_gudang.csv"):
    """Membaca dataset awal dari berkas CSV dan menginisialisasi Hash Table."""
    inventaris = []
    hash_table = CustomHashTable(size=13)

    if not os.path.exists(filepath):
        print(f"[PERINGATAN] File '{filepath}' tidak ditemukan. Memulai dengan data kosong.")
        return inventaris, hash_table

    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            paket = {
                "resi_id": int(row["resi_id"]),
                "kode_barang": row["kode_barang"].strip(),
                "nama_barang": row["nama_barang"].strip(),
                "kategori": row["kategori"].strip(),
                "berat_kg": float(row["berat_kg"]),
                "expired_date": row["expired_date"].strip(),
                "kondisi": row["kondisi"].strip(),
                "rak_tujuan": row["rak_tujuan"].strip(),
            }
            inventaris.append(paket)
            hash_table.insert(paket["kode_barang"], paket)

    return inventaris, hash_table


# ==============================================================================
# MODUL 6: PENGUJIAN KINERJA EMPIRIS (BENCHMARK RUNTIME)
# ==============================================================================
def jalankan_benchmark_empiris(inventaris):
    """Mengukur waktu eksekusi aktual (ms) dari seluruh algoritma utama."""
    print("\n" + "=" * 78)
    print(f"BENCHMARK KINERJA EMPIRIS LOGIROUTE ENGINE (N = {len(inventaris)} Paket)")
    print("=" * 78)

    # 1. Bubble Sort
    t0 = time.perf_counter()
    for _ in range(100):
        bubble_sort_berat(inventaris)
    t_bubble = ((time.perf_counter() - t0) / 100) * 1000

    # 2. Selection Sort
    t0 = time.perf_counter()
    for _ in range(100):
        selection_sort_expired(inventaris)
    t_selection = ((time.perf_counter() - t0) / 100) * 1000

    # 3. Quick Sort
    t0 = time.perf_counter()
    for _ in range(100):
        sorted_data = quick_sort_resi(inventaris)
    t_quick = ((time.perf_counter() - t0) / 100) * 1000

    # 4. Linear Search (Worst-case target di akhir)
    target_nama = inventaris[-1]["nama_barang"]
    t0 = time.perf_counter()
    for _ in range(1000):
        linear_search_nama(inventaris, target_nama)
    t_linear = ((time.perf_counter() - t0) / 1000) * 1000

    # 5. Binary Search (pada data terurut)
    target_resi = sorted_data[-1]["resi_id"]
    t0 = time.perf_counter()
    for _ in range(1000):
        binary_search_resi(sorted_data, target_resi)
    t_binary = ((time.perf_counter() - t0) / 1000) * 1000

    # 6. BFS & DFS
    t0 = time.perf_counter()
    for _ in range(1000):
        bfs_shortest_path(GUDANG_GRAPH, "A", "G")
    t_bfs = ((time.perf_counter() - t0) / 1000) * 1000

    t0 = time.perf_counter()
    for _ in range(1000):
        dfs_patrol_inspeksi(GUDANG_GRAPH, "A")
    t_dfs = ((time.perf_counter() - t0) / 1000) * 1000

    print(f"{'Algoritma':<32} | {'Kompleksitas':<14} | {'Rata-rata Waktu (ms)':<20}")
    print("-" * 78)
    print(f"{'Bubble Sort (Berat)':<32} | {'O(N^2)':<14} | {t_bubble:.4f} ms")
    print(f"{'Selection Sort (Expired)':<32} | {'O(N^2)':<14} | {t_selection:.4f} ms")
    print(f"{'Quick Sort (Resi ID)':<32} | {'O(N log N)':<14} | {t_quick:.4f} ms")
    print(f"{'Linear Search (Nama Barang)':<32} | {'O(N)':<14} | {t_linear:.5f} ms")
    print(f"{'Binary Search (Resi ID)':<32} | {'O(log N)':<14} | {t_binary:.5f} ms")
    print(f"{'BFS Shortest Path (A -> G)':<32} | {'O(V + E)':<14} | {t_bfs:.5f} ms")
    print(f"{'DFS Patroli Gudang (7 Zona)':<32} | {'O(V + E)':<14} | {t_dfs:.5f} ms")
    print("=" * 78)


# ==============================================================================
# ANTARMUKA PENGGUNA BERBASIS CLI (MAIN MENU)
# ==============================================================================
def cetak_tabel_paket(daftar_paket, limit=10):
    """Menampilkan daftar paket dalam format tabel terminal yang rapi."""
    print("-" * 102)
    print(f"{'Resi ID':<8} | {'Kode':<7} | {'Nama Barang':<38} | {'Kategori':<10} | {'Berat':<6} | {'Expired':<10} | {'Rak':<6}")
    print("-" * 102)
    for p in daftar_paket[:limit]:
        nama_potong = (p["nama_barang"][:35] + "...") if len(p["nama_barang"]) > 38 else p["nama_barang"]
        print(
            f"{p['resi_id']:<8} | {p['kode_barang']:<7} | {nama_potong:<38} | "
            f"{p['kategori']:<10} | {p['berat_kg']:<6.2f} | {p['expired_date']:<10} | {p['rak_tujuan']:<6}"
        )
    print("-" * 102)
    if len(daftar_paket) > limit:
        print(f"Menampilkan {limit} dari total {len(daftar_paket)} paket.")


def main():
    inventaris, hash_table = muat_data_csv("data_paket_gudang.csv")
    while True:
        print("\n" + "=" * 58)
        print("      LOGIROUTE ENGINE - SMARTLOGISTICS HUB v1.0")
        print("=" * 58)
        print(f"Status Memori: {len(inventaris)} Paket Aktif | Hash Buckets: {hash_table.size}")
        print("-" * 58)
        print("1. Registrasi Paket Baru (Modul 1: Validasi & Intake)")
        print("2. Tampilkan Status Custom Hash Table (Modul 2: Bucket & Kolisi)")
        print("3. Menu Sorting Inventaris (Modul 3: Bubble, Selection, Quick)")
        print("4. Menu Pencarian Paket (Modul 4: Linear & Binary Search)")
        print("5. Navigasi Jalur Terpendek AGV - BFS (Modul 5: Rute Optimal)")
        print("6. Tur Patroli Inspeksi Lorong - DFS (Modul 5: Penelusuran Penuh)")
        print("7. Jalankan Uji Kinerja Empiris Runtime (Modul 6: Benchmark)")
        print("8. Muat Data Sampel CSV / Reset Data")
        print("0. Keluar dari Sistem")
        print("=" * 58)

        pilihan = input("Pilih Menu [0-8]: ").strip()

        if pilihan == "1":
            sukses, pesan, paket = registrasi_paket(inventaris, hash_table)
            print("\n" + pesan)
            if sukses and paket:
                cetak_tabel_paket([paket], limit=1)

        elif pilihan == "2":
            hash_table.display_table(max_items_per_bucket=4)
            cari_kode = input("Masukkan Kode Barang untuk lookup O(1) (atau Enter untuk lewati): ").strip().upper()
            if cari_kode:
                hasil, idx = hash_table.search(cari_kode)
                if hasil:
                    print(f"[DITEMUKAN di Bucket #{idx:02d}] {hasil['nama_barang']} -> Rak {hasil['rak_tujuan']} ({hasil['kondisi']})")
                else:
                    print(f"[TIDAK DITEMUKAN] Kode '{cari_kode}' tidak ada di Bucket #{idx:02d}.")

        elif pilihan == "3":
            print("\n--- PILIH ALGORITMA SORTING (MODUL 3) ---")
            print("a. Bubble Sort    -> Urut Berat Paket (Ringan ke Terberat)")
            print("b. Selection Sort -> Urut Tanggal Kedaluwarsa (FEFO Terdekat)")
            print("c. Quick Sort     -> Urut Resi ID (Kecil ke Besar - Rekursif)")
            sub = input("Pilih [a/b/c]: ").strip().lower()
            if sub == "a":
                hasil = bubble_sort_berat(inventaris)
                print("\n[HASIL BUBBLE SORT - BERAT PAKET ASCENDING (TOP 10)]")
                cetak_tabel_paket(hasil, limit=10)
            elif sub == "b":
                hasil = selection_sort_expired(inventaris)
                print("\n[HASIL SELECTION SORT - EXPIRED DATE TERDEKAT (TOP 10)]")
                cetak_tabel_paket(hasil, limit=10)
            elif sub == "c":
                inventaris = quick_sort_resi(inventaris)
                print("\n[HASIL QUICK SORT REKURSIF - RESI ID ASCENDING (TOP 10)]")
                cetak_tabel_paket(inventaris, limit=10)
            else:
                print("Pilihan tidak valid.")

        elif pilihan == "4":
            print("\n--- PILIH METODE PENCARIAN (MODUL 4) ---")
            print("a. Linear Search -> Cari Nama Barang (Parsial / Data Acak)")
            print("b. Binary Search -> Cari Resi ID (Wajib Terurut)")
            sub = input("Pilih [a/b]: ").strip().lower()
            if sub == "a":
                kw = input("Masukkan kata kunci Nama Barang: ").strip()
                hasil, iterasi = linear_search_nama(inventaris, kw)
                print(f"\n[LINEAR SEARCH] Ditemukan {len(hasil)} paket dalam {iterasi} iterasi:")
                if hasil:
                    cetak_tabel_paket(hasil, limit=15)
            elif sub == "b":
                try:
                    target = int(input("Masukkan 5 digit Resi ID: ").strip())
                    paket, iterasi, auto_sorted, inventaris = binary_search_resi(inventaris, target)
                    if auto_sorted:
                        print("[INFO] Data belum terurut -> Sistem menjalankan Quick Sort otomatis terlebih dahulu.")
                    if paket:
                        print(f"[BINARY SEARCH] Paket ditemukan dalam {iterasi} langkah perbandingan:")
                        cetak_tabel_paket([paket], limit=1)
                    else:
                        print(f"[BINARY SEARCH] Resi #{target} tidak ditemukan ({iterasi} langkah).")
                except ValueError:
                    print("Resi ID harus berupa bilangan bulat.")
            else:
                print("Pilihan tidak valid.")

        elif pilihan == "5":
            print("\n--- NAVIGASI RUTE TERPENDEK AGV (MODUL 5 - BFS) ---")
            for kode, desk in ZONA_DESKRIPSI.items():
                print(f"  Zona {kode}: {desk}")
            tujuan = input("Masukkan Zona Tujuan [B-G] atau Kode Rak (misal R-301): ").strip().upper()
            node_tujuan = tujuan if tujuan in GUDANG_GRAPH else petakan_rak_ke_zona(tujuan)
            jalur = bfs_shortest_path(GUDANG_GRAPH, "A", node_tujuan)
            if jalur:
                print(f"\n[RUTE OPTIMAL BFS] A -> {node_tujuan} ({ZONA_DESKRIPSI[node_tujuan]})")
                print(f"Lintasan Terpendek : {' -> '.join(jalur)}")
                print(f"Jumlah Lompatan    : {len(jalur) - 1} lorong (hop)")
            else:
                print("Zona tujuan tidak valid atau tidak terjangkau.")

        elif pilihan == "6":
            urutan, terisolasi = dfs_patrol_inspeksi(GUDANG_GRAPH, "A")
            print("\n--- TUR PATROLI INSPEKSI LORONG GUDANG (MODUL 5 - DFS) ---")
            print(f"Urutan Kunjungan DFS : {' -> '.join(urutan)}")
            for idx, z in enumerate(urutan, 1):
                print(f"  Langkah {idx}: Zona {z} - {ZONA_DESKRIPSI[z]}")
            if not terisolasi:
                print("Status Konektivitas  : VALID (Seluruh 7 zona terhubung, 0 zona terisolasi).")
            else:
                print(f"Status Konektivitas  : PERINGATAN! Zona terisolasi: {terisolasi}")

        elif pilihan == "7":
            jalankan_benchmark_empiris(inventaris)

        elif pilihan == "8":
            inventaris, hash_table = muat_data_csv("data_paket_gudang.csv")
            print(f"\n[RESET BERHASIL] {len(inventaris)} paket dimuat ulang dari data_paket_gudang.csv.")

        elif pilihan == "0":
            print("Terima kasih telah menggunakan LogiRoute Engine. Sistem dimatikan.")
            break
        else:
            print("Pilihan menu tidak valid. Silakan masukkan angka 0-8.")


if __name__ == "__main__":
    main()