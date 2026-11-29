# AR_state-sesi_4: Fungsi State Sesi

## Tujuan

Menyiapkan state awal setiap sesi dan mengembalikan pertimbangan ketika user membatalkan halaman penentuan.

## Context

- `main.py` memanggil `sc.reset_state()` sekali sebelum menampilkan home page.
- `counter`, `urutan`, `daftar_pertimbangan`, dan `makanan_lucky_terpilih` adalah variabel global di `shortcuts.py`.
- `daftar_pertimbangan` dipakai `berikan_rekomendasi_makanan()` dan elemennya dihapus saat pertimbangan dipilih.
- Saat user memilih Kembali di halaman penentuan, pertimbangan yang sudah dihapus perlu dipasang lagi agar bisa dipilih ulang.

## Steps

- Isi fungsi `reset_state() -> None` di `shortcuts.py`: set `counter = 0`, isi ulang `urutan` dan `daftar_pertimbangan`, lalu `makanan_lucky_terpilih = None`.
- Gunakan `global` untuk menulis ke variabel tersebut.
- Isi fungsi `kembalikan_pertimbangan(pertimbangan: str) -> None`: sisipkan kembali `pertimbangan` ke posisi semula menurut urutan `Lokasi`, `Harga`, `Isi Piring`.
- Kurangi `counter` maksimal sampai 0 agar label pertimbangan kembali benar.

## Testing

- Setelah `berikan_rekomendasi_makanan()` dijalankan, `reset_state()` mengembalikan daftar dan counter ke kondisi awal.
- Memanggil `kembalikan_pertimbangan("Harga")` setelah Harga dihapus membuat Harga muncul lagi di urutan semula.
- `counter` tidak menjadi negatif setelah pembatalan.
- `makanan_lucky_terpilih` ikut kosong setelah reset.
