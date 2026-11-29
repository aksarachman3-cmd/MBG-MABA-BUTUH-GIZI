"""Alur kerja utama program MBG (Maba Butuh Gizi).

Seluruh halaman dan fungsi pembantu berada di shortcuts.py. File ini hanya
mengatur state tiap sesi, routing antar halaman, dan urutan pemanggilan fungsi.
"""

import sys

from database import database
import shortcuts as sc


def jalankan_rekomendasi(hasil: list) -> list | None:
    """Jalankan pertimbangan sampai selesai atau user membatalkan."""
    while sc.daftar_pertimbangan:
        pertimbangan = sc.berikan_rekomendasi_makanan()

        if pertimbangan == "":
            if sc.konfirmasi_keluar("Berikan Rekomendasi Makanan"):
                return None
            continue

        if pertimbangan == "Lokasi":
            lokasi = sc.penentuan_lokasi()
            if lokasi is None:
                if sc.konfirmasi_keluar("Penentuan Lokasi"):
                    return None
                sc.kembalikan_pertimbangan(pertimbangan)
                continue
            hasil = sc.check_lokasi(lokasi, hasil)
        elif pertimbangan == "Harga":
            rentang = sc.penentuan_harga()
            if rentang is None:
                if sc.konfirmasi_keluar("Penentuan Harga"):
                    return None
                sc.kembalikan_pertimbangan(pertimbangan)
                continue
            hasil = sc.check_harga(rentang, hasil)
        elif pertimbangan == "Isi Piring":
            komponen = sc.penentuan_isi_piring()
            if komponen is None:
                if sc.konfirmasi_keluar("Penentuan Isi Piring"):
                    return None
                sc.kembalikan_pertimbangan(pertimbangan)
                continue
            hasil = sc.check_isi_piring(komponen, hasil)

    return hasil


def jalankan_pemesanan(daftar_makanan: list) -> None:
    """Pilih slot waktu, konfirmasi makanan, lalu tampilkan hasil pemesanan."""
    while True:
        slot = sc.pemesanan()
        if slot is not None:
            break
        if sc.konfirmasi_keluar("Pemesanan Makanan"):
            return

    pesanan = sc.konfirmasi_pemesanan(daftar_makanan)
    if not pesanan:
        return

    sc.jeda_halaman()
    if sc.konfirmasi_akhir_pemesanan(pesanan, slot):
        print("✅ Pemesanan berhasil dibuat. Sampai jumpa besok!\n")
    else:
        print("❌ Pemesanan dibatalkan.\n")


def jalankan_program() -> None:
    """Jalankan sesi program dari home page sampai user memilih Exit."""
    while True:
        sc.reset_state()
        hasil = list(database)

        pilihan = sc.home_page()
        if pilihan == 1:
            hasil_rekomendasi = jalankan_rekomendasi(hasil)
            if hasil_rekomendasi is None:
                continue
            if not hasil_rekomendasi:
                sc.jeda_halaman()
                print("⚠️ Tidak ada makanan yang sesuai dengan pertimbangan Anda.\n")
                continue
            if sc.hasil_rekomendasi(hasil_rekomendasi):
                jalankan_pemesanan(hasil_rekomendasi)
        elif pilihan == 2:
            if sc.im_feeling_lucky():
                jalankan_pemesanan([sc.makanan_lucky_terpilih])
        elif pilihan == 3:
            if sc.konfirmasi_keluar():
                break


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stdin.reconfigure(encoding="utf-8")
    jalankan_program()
