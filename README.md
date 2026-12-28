Sistem Kasir Warkop Walikota — Tugas Akhir Dasar Pemrograman (CLI, Python murni, tanpa library eksternal)

## Anggota Kelompok 3
Raihan Novis Pratama 266250103  Fungsi Menu & Validasi Stok 
Nabila 266250104 Fungsi Diskon & Biaya Varian
Rashif 266250102 Fungsi Validasi String Voucher 
Ryan 266250101 Fungsi Struk & File I/O Laporan 

## Pembagian Tugas
Raihan — 'raihan_proses_pesanan': menampilkan menu, menerima input kode menu & jumlah porsi berulang, memvalidasi sisa stok (menolak tanpa crash), mengurangi stok real-time saat pesanan dikonfirmasi.
Nabila — 'nabila_hitung_diskon_biaya': menghitung subtotal, diskon 12% (jika pesanan ≥2 jenis menu berbeda), dan biaya bungkus Rp1.500 per item kategori Makanan.
Rashif — 'rashif_cek_voucher': memvalidasi kode voucher sesuai aturan Kelompok 3 (panjang 8 karakter, mengandung "WKP" di indeks 2–4, 2 digit akhir yang hasil kalinya = 2 digit akhir NIM ketua yaitu 03 → hasil kali harus 3), mengembalikan True/False.
Ryan — 'ryan_laporan_harian' & 'ryan_tampilkan_total_harian': mencetak struk ke terminal, menyimpan transaksi ke `laporan_warkop_walikota.txt` (mode append), dan membaca ulang file untuk menampilkan Total Pendapatan Harian saat kasir ditutup.

## Aturan Bisnis Kelompok 3
Diskon: 12% jika memesan minimal 2 jenis menu berbeda.
Voucher (bonus Rp5.000): panjang 8 karakter, indeks ke-2 s.d. ke-4 = "WKP", 2 karakter terakhir berupa angka yang hasil kalinya sama dengan 2 digit akhir NIM ketua (03 → hasil kali = 3). Contoh voucher valid: `RHWKPZ13`, `XXWKPY31`.
Biaya tambahan: biaya bungkus Rp1.500 per item kategori Makanan (Pisang Epe, Jalangkote).

## Cara Menjalankan
```
python3 TugasAkhir_Kelompok3_WarkopWalikota.py
```
1. Ketik `PESAN` untuk memulai transaksi baru, masukkan nama pelanggan.
2. Masukkan kode menu dan jumlah porsi (ketik `0` jika sudah selesai memesan).
3. Masukkan kode voucher jika ada (kosongkan jika tidak ada).
4. Struk tercetak di terminal dan tersimpan ke `laporan_warkop_walikota.txt`.
5. Ulangi untuk pelanggan berikutnya, atau ketik `TUTUP KASIR` untuk mengakhiri shift dan menampilkan Total Pendapatan Harian.

## Batasan Teknis
Tidak ada `import`, tidak ada dictionary/set/list comprehension/lambda/try-except/class. Hanya variabel, tipe data primitif, list paralel, string slicing/method dasar, if-elif-else, while/for, fungsi (`def`), dan `open()`.
