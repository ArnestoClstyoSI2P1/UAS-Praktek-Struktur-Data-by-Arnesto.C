
# Sebuah toko elektronik ingin membuat sistem sederhana untuk mengelola data produk.Setiap produk memiliki data:
# - Kode Produk
# - Nama Produk
# - Harga
# Program harus menggunakan Hash Table untuk menyimpan data berdasarkan Kode Produk, sedangkan daftar produk dapat diurutkan berdasarkan Harga.

# Tugas
# Buatlah program Python yang memiliki fitur berikut.
# 1， Menambahkan data produk ke dalam Hash Table menggunakan fungsi hash:
# hash(key) = key % 10
# Gunakan metode Linear Probing apabila terjadi collision.
# 2.Menampilkan seluruh data produk
# 3.Mencari data produk berdasarkan Kode Produk.
# 4.Mengurutkan seluruh produk berdasarkan Harga secara Ascending menggunakan Selection Sort atau Insertion Sort.
# 5.Menampilkan hasil pengurutan.
# Contoh Data Uji

# Kode Nama      Harga
# 101  Mouse     120. 000
# 205  Keyboard  250.000
# 118  Flashdisk 85.000
# 310  Monitor   1.750, 000
# 412  Printer   950.000

# Kriteria Penilaian (50 poin)
# Kriteria                           Poin
# Implementasi Hash Table             15
# Penanganan Collision                10
# Implementasi Searching              10
# Implementasi Sorting                10
# Tampilan Program dan Kerapian Kode  5

# Jawaban:
print("===============================================================")
print("Jawaban UAS Praktek Struktur Data: ")
class Produk:
    def __init__(self, kode, nama, harga):
        self.kode = kode
        self.nama = nama
        self.harga = harga

class TokoElektronik:
    def __init__(self):
        self.SIZE = 10
        self.table = [None] * self.SIZE

    def _hash_function(self, key):
        return key % self.SIZE

    # 1. Menambah data dengan Linear Probing
    def tambah_produk(self, kode, nama, harga):
        produk_baru = Produk(kode, nama, harga)
        index = self._hash_function(kode)
        start_index = index
        
        while self.table[index] is not None:
            if self.table[index].kode == kode:
                self.table[index] = produk_baru
                return True
            
            index = (index + 1) % self.SIZE
            if index == start_index:
                print(f"\n[Gagal] Hash Table sudah penuh! Tidak bisa menambah {nama}.")
                return False
                
        self.table[index] = produk_baru
        return True

    # 2. Menampilkan seluruh data di dalam Hash Table
    def tampilkan_semua(self):
        print(f"\n{'='*55}")
        print(f"{'ISI HASH TABLE (Berdasarkan Indeks)':^55}")
        print(f"{'='*55}")
        print(f"{'Slot':<6} | {'Kode':<6} | {'Nama Produk':<15} | {'Harga':<15}")
        print(f"{'-'*55}")
        for i in range(self.SIZE):
            if self.table[i] is not None:
                print(f"[{i}]    | {self.table[i].kode:<6} | {self.table[i].nama:<15} | Rp {self.table[i].harga:,.0f}")
            else:
                print(f"[{i}]    | Kosong")
        print(f"{'='*55}")

    # 3. Mencari produk berdasarkan Kode Produk (Single/Massal)
    def cari_produk(self, kode):
        index = self._hash_function(kode)
        start_index = index
        
        while self.table[index] is not None:
            if self.table[index].kode == kode:
                return self.table[index], index
            index = (index + 1) % self.SIZE
            if index == start_index:
                break
                
        return None, -1

    # 4 & 5. Mengurutkan berdasarkan Harga (Insertion Sort) & Menampilkannya
    def urutkan_dan_tampilkan_harga(self):
        daftar_produk = [p for p in self.table if p is not None]
        
        if not daftar_produk:
            print("\n[Peringatan] Belum ada data produk untuk diurutkan!")
            return

        # Algoritma Insertion Sort (Ascending)
        for i in range(1, len(daftar_produk)):
            key_item = daftar_produk[i]
            j = i - 1
            while j >= 0 and daftar_produk[j].harga > key_item.harga:
                daftar_produk[j + 1] = daftar_produk[j]
                j -= 1
            daftar_produk[j + 1] = key_item

        print(f"\n{'='*55}")
        print(f"{'DAFTAR PRODUK TERURUT BERDASARKAN HARGA':^55}")
        print(f"{'='*55}")
        print(f"{'Kode':<6} | {'Nama Produk':<15} | {'Harga':<15}")
        print(f"{'-'*55}")
        for p in daftar_produk:
            print(f"{p.kode:<6} | {p.nama:<15} | Rp {p.harga:,.0f}")
        print(f"{'='*55}")


if __name__ == "__main__":
    toko = TokoElektronik()
    
    # Memasukkan Data Uji Awal secara otomatis agar tabel tidak kosong
    data_uji = [
        (101, "Mouse", 120000),
        (205, "Keyboard", 250000),
        (118, "Flashdisk", 85000),
        (310, "Monitor", 1750000),
        (412, "Printer", 950000)
    ]
    for kode, nama, harga in data_uji:
        toko.tambah_produk(kode, nama, harga)

    # Loop Menu Interaktif
    while True:
        print(f"\n{'='*20} MENU TOKO ELEKTRONIK {'='*20}")
        print("1. Tampilkan Semua Produk (Hash Table)")
        print("2. Cari Produk (Bisa satu atau banyak kode sekaligus)")
        print("3. Urutkan Produk Berdasarkan Harga (Insertion Sort)")
        print("4. Tambah Produk Baru")
        print("5. Keluar Aplikasi")
        print("="*62)
        
        pilihan = input("Pilih menu (1-5): ").strip()
        
        if pilihan == "1":
            toko.tampilkan_semua()
            
        elif pilihan == "2":
            input_user = input("Masukkan kode produk yang dicari: ").strip()
            
            # Memecah input user berdasarkan koma untuk mendukung pencarian massal secara manual
            kode_dicari = [k.strip() for k in input_user.split(",") if k.strip()]
            
            if not kode_dicari:
                print("[Error] Input tidak boleh kosong!")
                continue
                
            print(f"\n{'-'*58}")
            print(f"{'Kode':<6} | {'Status Pencaruan':<16} | {'Nama Produk':<15} | {'Harga':<15}")
            print(f"{'-'*58}")
            
            for k in kode_dicari:
                if k.isdigit():
                    kode_int = int(k)
                    produk, idx = toko.cari_produk(kode_int)
                    if produk:
                        print(f"{produk.kode:<6} | Ditemukan (Slot {idx}) | {produk.nama:<15} | Rp {produk.harga:,.0f}")
                    else:
                        print(f"{kode_int:<6} | Tidak Ditemukan  | {'-':<15} | {'-':<15}")
                else:
                    print(f"{k:<6} | Kode Harus Angka | {'-':<15} | {'-':<15}")
            print(f"{'-'*58}")
            
        elif pilihan == "3":
            toko.urutkan_dan_tampilkan_harga()
            
        elif pilihan == "4":
            print("\n--- Tambah Produk Baru ---")
            try:
                kode = int(input("Masukkan Kode Produk (Angka): "))
                nama = input("Masukkan Nama Produk: ").strip()
                harga = int(input("Masukkan Harga Produk (Angka): "))
                
                if nama == "":
                    print("[Error] Nama produk tidak boleh kosong!")
                    continue
                    
                sukses = toko.tambah_produk(kode, nama, harga)
                if sukses:
                    print(f"[Sukses] Produk '{nama}' berhasil ditambahkan ke Hash Table!")
            except ValueError:
                print("[Error] Input Kode dan Harga harus berupa angka integers!")
                
        elif pilihan == "5":
            print("\nTerima kasih! Program selesai.")
            break
        else:
            print("[Error] Pilihan menu tidak valid. Silakan pilih 1-5.")
print("===============================================================")