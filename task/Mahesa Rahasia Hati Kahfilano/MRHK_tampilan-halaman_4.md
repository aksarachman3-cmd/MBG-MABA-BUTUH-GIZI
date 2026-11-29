# MRHK_tampilan-halaman_4: Gap Enter dan Header Sejajar

## Tujuan

Menyeragamkan tampilan antar halaman dengan satu baris kosong dan judul yang sejajar di tengah garis pembatas.

## Context

- Setiap perpindahan halaman harus ada pemisah agar output tidak menumpuk.
- Garis pembatas terdiri dari 27 tanda `=`.
- Judul di tengah memakai format `{judul:^{lebar}}`.
- Kedua fungsi dipakai semua halaman, jadi tidak boleh meminta input.

## Steps

- Isi fungsi `jeda_halaman() -> None` di `shortcuts.py`: cetak satu baris kosong dengan `print()`.
- Isi fungsi `tampilkan_header(judul: str) -> None`: panggil `jeda_halaman()`, lalu cetak garis, judul terpusat, dan garis lagi diikuti satu baris kosong.
- Gunakan kedua fungsi di semua halaman sebelum menampilkan menu.

## Testing

- `jeda_halaman()` menambah tepat satu baris kosong.
- `tampilkan_header("Penentuan Harga")` menghasilkan garis, judul terpusat, lalu garis dengan panjang sama.
- Panjang garis atas dan bawah sama, yaitu 27 karakter.
- Judul dengan panjang ganjil tetap berada di tengah tanpa error.
