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
