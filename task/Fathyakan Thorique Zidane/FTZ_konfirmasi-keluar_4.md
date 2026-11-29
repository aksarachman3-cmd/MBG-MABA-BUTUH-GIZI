# FTZ_konfirmasi-keluar_4: Konfirmasi Keluar Halaman

## Tujuan

Mencegah user keluar dari halaman atau program secara tidak sengaja dengan meminta konfirmasi Y/N.

## Context

- Dipanggil `main.py` saat user memilih Exit di home page atau Kembali di halaman lain.
- Parameter `nama_halaman` opsional; jika diisi, sebutkan nama halaman yang akan ditinggalkan.
- Jika user menjawab N, `main.py` mengembalikan user ke halaman sebelumnya, bukan keluar.
- Prompt memakai tanda ⚠️ supaya status konfirmasi mudah dikenali.

## Steps

- Isi fungsi `konfirmasi_keluar(nama_halaman: str = "") -> bool` di `shortcuts.py`.
- Tampilkan header `Konfirmasi Keluar` memakai `tampilkan_header(...)`.
- Tampilkan kalimat tujuan: sebut nama halaman jika parameter diisi, jika tidak sebut keluar dari program.
- Ulangi prompt `⚠️ Apakah Anda yakin ingin keluar (Y/N) ?` sampai jawaban Y atau N.
- Kembalikan `True` untuk Y dan `False` untuk N.

## Testing

- `konfirmasi_keluar()` tanpa argumen menampilkan kalimat keluar dari program.
- `konfirmasi_keluar("Penentuan Harga")` menyebut nama halaman tersebut.
- Jawaban Y mengembalikan `True`, N mengembalikan `False`.
- Jawaban selain Y/N ditolak.
