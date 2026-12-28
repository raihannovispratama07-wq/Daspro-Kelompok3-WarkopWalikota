# TugasAkhir_Kelompok3_WarkopWalikota.py
# Mata Kuliah: Dasar Pemrograman
# Kelas Informatika: 4
# Kelompok 3 - Warkop Walikota
# Anggota: Raihan Novis Pratama 266250103 (Ketua), Nabila 266250104, Rashif 266250102, Ryan 266250101

# ANGGOTA 1 - RAIHAN | Fungsi: Menu & Validasi Stok
def raihan_proses_pesanan(kode_menu, nama_menu, kategori_menu, harga_menu, stok_menu):
    pesanan_kode = []
    pesanan_nama = []
    pesanan_kategori = []
    pesanan_harga = []
    pesanan_jumlah = []
    print("\n===== DAFTAR MENU WARKOP WALIKOTA =====")
    i = 0
    while i < len(kode_menu):
        print(str(kode_menu[i]) + ". " + nama_menu[i] + " (" + kategori_menu[i] + ") - Rp" + str(harga_menu[i]) + " - Stok: " + str(stok_menu[i]) + " porsi")
        i = i + 1
    print("========================================")
    lanjut_pesan = "y"
    while lanjut_pesan == "y" or lanjut_pesan == "Y":
        kode_input_angka = int(input("Masukkan kode menu (0 untuk selesai pesan): "))
        if kode_input_angka == 0:
            break
        index_menu = -1
        j = 0
        while j < len(kode_menu):
            if kode_menu[j] == kode_input_angka:
                index_menu = j
            j = j + 1
        if index_menu == -1:
            print("Kode menu tidak ditemukan. Silakan ulangi.")
        else:
            jumlah_angka = int(input("Masukkan jumlah porsi " + nama_menu[index_menu] + ": "))
            if jumlah_angka <= 0:
                print("Jumlah tidak valid.")
            elif jumlah_angka > stok_menu[index_menu]:
                print("Stok tidak mencukupi. Sisa stok " + nama_menu[index_menu] + " hanya " + str(stok_menu[index_menu]) + " porsi.")
            else:
                stok_menu[index_menu] = stok_menu[index_menu] - jumlah_angka
                sudah_ada = -1
                k = 0
                while k < len(pesanan_kode):
                    if pesanan_kode[k] == kode_input_angka:
                        sudah_ada = k
                    k = k + 1
                if sudah_ada == -1:
                    pesanan_kode.append(kode_input_angka)
                    pesanan_nama.append(nama_menu[index_menu])
                    pesanan_kategori.append(kategori_menu[index_menu])
                    pesanan_harga.append(harga_menu[index_menu])
                    pesanan_jumlah.append(jumlah_angka)
                else:
                    pesanan_jumlah[sudah_ada] = pesanan_jumlah[sudah_ada] + jumlah_angka
                print(nama_menu[index_menu] + " x" + str(jumlah_angka) + " ditambahkan ke pesanan.")
        lanjut_pesan = input("Tambah menu lain? (y/n): ")
    return pesanan_kode, pesanan_nama, pesanan_kategori, pesanan_harga, pesanan_jumlah

# ANGGOTA 2 - NABILA | Fungsi: Diskon & Biaya Varian (diskon 12% jika >=2 jenis menu, biaya bungkus Rp1.500/porsi Makanan)
def nabila_hitung_diskon_biaya(pesanan_nama, pesanan_kategori, pesanan_harga, pesanan_jumlah):
    subtotal = 0
    i = 0
    while i < len(pesanan_nama):
        subtotal = subtotal + (pesanan_harga[i] * pesanan_jumlah[i])
        i = i + 1
    diskon = 0
    if len(pesanan_nama) >= 2:
        diskon = subtotal * 0.12
    biaya_bungkus = 0
    i = 0
    while i < len(pesanan_kategori):
        if pesanan_kategori[i] == "Makanan":
            biaya_bungkus = biaya_bungkus + (1500 * pesanan_jumlah[i])
        i = i + 1
    return subtotal, diskon, biaya_bungkus

# ANGGOTA 3 - RASHIF | Fungsi: Validasi Voucher (8 char, 'WKP' di indeks 2..4, 2 angka akhir dikali = 2 digit akhir NIM ketua)
def rashif_cek_voucher(kode_voucher, nim_ketua):
    valid = False
    if len(kode_voucher) == 8:
        bagian_tengah = kode_voucher[2:5]
        dua_char_akhir = kode_voucher[6:8]
        if bagian_tengah == "WKP" and dua_char_akhir.isdigit():
            hasil_kali = int(dua_char_akhir[0]) * int(dua_char_akhir[1])
            if hasil_kali == nim_ketua % 100:
                valid = True
    return valid

# ANGGOTA 4 - RYAN | Fungsi: Struk & File I/O Laporan
def ryan_laporan_harian(nama_pelanggan, pesanan_nama, pesanan_harga, pesanan_jumlah, subtotal, diskon, voucher_potongan, biaya_bungkus, total_bayar, nama_file):
    print("\n========== STRUK PEMBAYARAN ==========")
    print("Pelanggan : " + nama_pelanggan)
    file_laporan = open(nama_file, "a")
    file_laporan.write("Pelanggan: " + nama_pelanggan + "\n")
    i = 0
    while i < len(pesanan_nama):
        baris_item = pesanan_nama[i] + " x" + str(pesanan_jumlah[i]) + " = Rp" + str(pesanan_harga[i] * pesanan_jumlah[i])
        print(baris_item)
        file_laporan.write("  " + baris_item + "\n")
        i = i + 1
    print("---------------------------------------")
    print("Subtotal        : Rp" + str(subtotal))
    print("Diskon          : Rp" + str(diskon))
    print("Potongan Voucher: Rp" + str(voucher_potongan))
    print("Biaya Bungkus   : Rp" + str(biaya_bungkus))
    print("TOTAL BAYAR     : Rp" + str(total_bayar))
    print("========================================")
    file_laporan.write("Subtotal: Rp" + str(subtotal) + "\n")
    file_laporan.write("Diskon: Rp" + str(diskon) + "\n")
    file_laporan.write("Potongan Voucher: Rp" + str(voucher_potongan) + "\n")
    file_laporan.write("Biaya Bungkus: Rp" + str(biaya_bungkus) + "\n")
    file_laporan.write("TOTAL: " + str(total_bayar) + "\n")
    file_laporan.write("=====TRANSAKSI SELESAI=====\n")
    file_laporan.close()

def ryan_tampilkan_total_harian(nama_file):
    file_pastikan_ada = open(nama_file, "a")
    file_pastikan_ada.close()
    total_pendapatan = 0
    file_baca = open(nama_file, "r")
    baris = file_baca.readline()
    while baris != "":
        baris_bersih = baris.strip()
        if baris_bersih[0:6] == "TOTAL:":
            total_pendapatan = total_pendapatan + int(baris_bersih[7:])
        baris = file_baca.readline()
    file_baca.close()
    print("\n============================================")
    print("TOTAL PENDAPATAN HARIAN: Rp" + str(total_pendapatan))
    print("============================================")

# PROGRAM UTAMA
NIM_KETUA = 266250103
nama_file_laporan = "laporan_warkop_walikota.txt"
kode_menu = [1, 2, 3, 4]
nama_menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori_menu = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga_menu = [15000, 12000, 18000, 10000]
stok_menu = [10, 8, 5, 12]

status_kasir = "BUKA"
while status_kasir == "BUKA":
    print("\n########## WARKOP WALIKOTA - KASIR ##########")
    pilihan = input("Ketik 'PESAN' untuk transaksi baru atau 'TUTUP KASIR' untuk mengakhiri shift: ").upper()
    if pilihan == "TUTUP KASIR":
        status_kasir = "TUTUP"
        ryan_tampilkan_total_harian(nama_file_laporan)
    elif pilihan == "PESAN":
        nama_pelanggan = input("Masukkan nama pelanggan: ")
        hasil_pesanan = raihan_proses_pesanan(kode_menu, nama_menu, kategori_menu, harga_menu, stok_menu)
        pesanan_nama = hasil_pesanan[1]
        if len(pesanan_nama) == 0:
            print("Tidak ada pesanan yang dibuat.")
        else:
            pesanan_kategori = hasil_pesanan[2]
            pesanan_harga = hasil_pesanan[3]
            pesanan_jumlah = hasil_pesanan[4]
            hasil_hitung = nabila_hitung_diskon_biaya(pesanan_nama, pesanan_kategori, pesanan_harga, pesanan_jumlah)
            subtotal = hasil_hitung[0]
            diskon = hasil_hitung[1]
            biaya_bungkus = hasil_hitung[2]
            kode_voucher = input("Masukkan kode voucher (kosongkan jika tidak ada): ")
            voucher_potongan = 0
            if len(kode_voucher) > 0:
                if rashif_cek_voucher(kode_voucher, NIM_KETUA):
                    voucher_potongan = 5000
                    print("Voucher valid! Potongan Rp5.000 diterapkan.")
                else:
                    print("Voucher tidak valid.")
            total_bayar = int(subtotal - diskon - voucher_potongan + biaya_bungkus)
            ryan_laporan_harian(nama_pelanggan, pesanan_nama, pesanan_harga, pesanan_jumlah, subtotal, diskon, voucher_potongan, biaya_bungkus, total_bayar, nama_file_laporan)
    else:
        print("Pilihan tidak dikenali. Ketik PESAN atau TUTUP KASIR.")

print("\nTerima kasih, shift kasir telah ditutup.")
