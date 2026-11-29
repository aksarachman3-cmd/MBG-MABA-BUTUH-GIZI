# DGN_konfirmasi-pemesanan_4: Konfirmasi Pemesanan dan Ringkasan

## Tujuan

Menyediakan halaman untuk memastikan makanan yang akan dipesan, mengulang pemesanan, lalu mengonfirmasi ringkasan akhir.

## Context

- Halaman ini dipanggil `main.py` setelah user menjawab Y di Hasil Rekomendasi atau I'm Feeling Lucky.
- `daftar_makanan` berisi entri dari database yang sudah difilter, atau satu entri acak dari I'm Feeling Lucky.
- Pilihan terakhir adalah `Selesai memesan`, bukan Kembali.
- Slot waktu sudah dipilih di `pemesanan()` sebelum konfirmasi akhir dipanggil.
- Tampilkan daftar dengan `sc.menampilkan_makanan(...)` agar formatnya seragam.

## Steps

- Isi fungsi `konfirmasi_pemesanan(daftar_makanan: list) -> list` di `shortcuts.py`.
- Tampilkan daftar makanan bernomor, ditambah opsi `Selesai memesan` di nomor terakhir.
- Validasi nomor dengan `sc.validasi_pilihan(a, b)` dan ulangi input yang tidak valid.
- Untuk tiap makanan yang dipilih, tanyakan Y/N; Y menambahkan entri ke list pesanan, N membatalkan pilihan itu.
- Tanyakan apakah ingin memesan makanan lain; Y mengulang halaman, N mengembalikan list pesanan.
- Isi fungsi `konfirmasi_akhir_pemesanan(pesanan: list, slot: int) -> bool`: tampilkan ringkasan pesanan dan waktu pengambilan, lalu kembalikan `True` untuk Y dan `False` untuk N.

## Testing

- Memilih satu makanan, menjawab Y, lalu N saat ditanya makanan lain mengembalikan list berisi satu entri.
- Menjawab Y pada pertanyaan ulang menampilkan halaman lagi dan bisa menambah entri kedua.
- Memilih `Selesai memesan` tanpa pesanan mengembalikan list kosong.
- Jawaban selain Y/N ditolak pada kedua fungsi.
- `konfirmasi_akhir_pemesanan` mengembalikan `True` untuk Y dan `False` untuk N.
