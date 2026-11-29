"""Kumpulan fungsi bersama MBG (Maba Butuh Gizi).

Seluruh halaman, validasi, dan pembantu alur ada di sini. Spesifikasi tiap
task tersimpan di folder `task/<nama anggota>/`.
"""

from database import database  # mengambil daftar data makanan dari file database.py
import random
counter = 0
urutan = ["Pertama", "Kedua", "Ketiga"]
daftar_pertimbangan = ["Lokasi", "Harga", "Isi Piring"]
makanan_lucky_terpilih = None


def reset_state() -> None:
    """Kembalikan counter ke 0, isi ulang urutan dan daftar_pertimbangan.

    Return: None.
    """
    global counter, urutan, daftar_pertimbangan, makanan_lucky_terpilih
    counter = 0
    urutan = ["Pertama", "Kedua", "Ketiga"]
    daftar_pertimbangan = ["Lokasi", "Harga", "Isi Piring"]
    makanan_lucky_terpilih = None


def jeda_halaman() -> None:
    """Berikan satu baris kosong sebagai pemisah antar halaman.

    Return: None.
    """
    print()


def tampilkan_header(judul: str) -> None:
    """Cetak judul halaman yang sejajar di tengah garis pembatas.

    Return: None.
    """
    garis = "=" * 27
    jeda_halaman()
    print(garis)
    print(f"{judul:^{len(garis)}}")
    print(garis + "\n")


def konfirmasi_keluar(nama_halaman: str = "") -> bool:
    """Tanyakan konfirmasi sebelum keluar dari halaman atau dari program.

    Return: True jika user yakin keluar, False jika user ingin tetap tinggal.
    """
    tampilkan_header("Konfirmasi Keluar")
    if nama_halaman:
        print(f"Anda akan keluar dari halaman {nama_halaman}.\n")
    else:
        print("Anda akan keluar dari program.\n")

    while True:
        jawaban = input("⚠️ Apakah Anda yakin ingin keluar (Y/N) ? ").strip().upper()
        if jawaban == "Y":
            return True
        if jawaban == "N":
            return False
        print("❌ Pilihan harus berupa Y/N!")


def kembalikan_pertimbangan(pertimbangan: str) -> None:
    """Pasang kembali pertimbangan yang dibatalkan saat user memilih Kembali.

    Return: None.
    """
    global counter
    urutan_asli = ["Lokasi", "Harga", "Isi Piring"]
    posisi = min(urutan_asli.index(pertimbangan), len(daftar_pertimbangan))
    daftar_pertimbangan.insert(posisi, pertimbangan)
    counter = max(counter - 1, 0)


def validasi_pilihan(a: int, b: int) -> bool:
    """Cek apakah pilihan a berada di rentang 1 sampai b (inklusif).
    Return: True jika 1 <= a <= b, False selainnya (termasuk bukan int).
    """
    return type(a) is int and 1 <= a <= b


def home_page() -> int:
    """Tampilkan menu utama dan baca pilihan user.

    Return: pilihan (1 = rekomendasi, 2 = I'm Feeling Lucky, 3 = Exit).
    """

    tampilkan_header("MBG (MABA BUTUH GIZI)")
    print("Selamat Datang di MBG!")
    print()
    print("1. Berikan Rekomendasi Makanan")
    print("2. I'm Feeling Lucky (Makanan Random)")
    print("3. Exit")
    print()

    while True:
        try:  # tes validasi input
            pilihan = int(input("Masukkan pilihan (1-3) = "))
            if validasi_pilihan(pilihan, 3):
                return pilihan
            print("❌ Pilihan di luar rentang! Masukkan angka 1-3.\n")
        except ValueError:  # alternatif untuk input di luar range yang tidak valid
            print("❌ Pilihan harus berupa angka 1-3.\n")


def berikan_rekomendasi_makanan() -> str:
    """Tampilkan sisa daftar_pertimbangan, baca pilihan, lalu hapus yang dipilih.

    Return: nilai dari daftar_pertimbangan[indeks] (mis. "Lokasi"), bukan literal
    hasil ketikan user. Teks "pertimbangan pertama/kedua/ketiga" diambil dari
    urutan[counter].
    """
    global counter, daftar_pertimbangan

    # Ambil urutan saat ini ("Pertama", "Kedua", "Ketiga") dari list urutan
    label_urutan = urutan[counter] if counter < len(
        urutan) else str(counter + 1)
    opsi_kembali = len(daftar_pertimbangan) + 1

    while True:
        tampilkan_header("Berikan Rekomendasi Makanan")
        print(f"Pilihlah Pertimbangan {label_urutan} Anda")

        # Tampilkan daftar pertimbangan yang tersisa mulai dari nomor 1
        for no_urut, pertimbangan in enumerate(daftar_pertimbangan, start=1):
            print(f"{no_urut}. {pertimbangan}")

        # Tampilkan Kembali sebagai opsi terakhir
        print(f"{opsi_kembali}. Kembali\n")

        # Input user
        try:
            pilihan = int(
                input(f"Masukkan pilihan (1-{opsi_kembali}) = ").strip())
        except ValueError:
            print(f"❌ Pilihan harus berupa angka 1-{opsi_kembali}.\n")
            continue

        # Validasi rentang 1 sampai opsi_kembali (termasuk Kembali)
        if not validasi_pilihan(pilihan, opsi_kembali):
            print(
                f"❌ Pilihan di luar rentang! Masukkan angka 1-{opsi_kembali}.\n")
            continue

        # Jika user memilih opsi terakhir (Kembali)
        if pilihan == opsi_kembali:
            return ""

        # Ambil nilai dari daftar_pertimbangan, hapus elemen yang dipilih, lalu update counter
        indeks = pilihan - 1
        terpilih = daftar_pertimbangan[indeks]
        daftar_pertimbangan.pop(indeks)
        counter += 1

        return terpilih


def penentuan_lokasi() -> str | None:
    """Tampilkan menu lokasi unik dari database.py (1-5) dan pilihan Kembali (6).

    Return: nama lokasi yang dipilih, atau None jika user memilih Kembali.
    """
    daftar_lokasi: list[str] = []
    for item in database:
        if item[1] not in daftar_lokasi:
            daftar_lokasi.append(item[1])

    opsi_kembali = len(daftar_lokasi) + 1

    tampilkan_header("Penentuan Lokasi")
    print("Pilihlah Lokasi Kantin yang Ingin Dituju")
    for no_urut, lokasi in enumerate(daftar_lokasi, start=1):
        print(f"{no_urut}. {lokasi}")
    print(f"{opsi_kembali}. Kembali\n")

    while True:
        teks = input(f"Masukkan pilihan (1-{opsi_kembali}) = ").strip()
        if not teks.isdigit():
            print(f"❌ Input tidak valid! Masukkan angka 1-{opsi_kembali}.\n")
            continue

        pilihan = int(teks)
        if not validasi_pilihan(pilihan, opsi_kembali):
            print(
                f"❌ Pilihan di luar rentang! Masukkan angka 1-{opsi_kembali}.\n")
            continue

        if pilihan == opsi_kembali:
            return None
        return daftar_lokasi[pilihan - 1]


def check_lokasi(lokasi: str, data: list) -> list:
    """Filter data makanan sehingga hanya entri dengan lokasi yang cocok tersisa.

    Return: list entri baru dengan lokasi == lokasi; list kosong jika tidak ada.
    """
    hasil = []
    for i in range(len(data)):
        if (data[i][1] == lokasi):
            hasil.append(data[i])
    return hasil


def penentuan_harga() -> int | None:
    """Tampilkan menu rentang sharga (1-6) dan pilihan Kembali (7).

    Return: nomor rentang 1-6, atau None jika user memilih Kembali.
    """
    tampilkan_header("Penentuan Harga")
    print("1. < 10.000")
    print("2. 10.000 - < 15.000")
    print("3. 15.000 - < 20.000")
    print("4. 20.000 - < 25.000")
    print("5. 25.000 - < 30.000")
    print("6. >= 30.000")
    print("7. Kembali\n")

    while True:  # Mengulang sampai pengguna memasukkan pilihan 1-7
        # Membaca input teks dan menghapus spasi di pinggirnya
        teks = input("Masukkan pilihan (1-7) = ").strip()

        if teks.isdigit():  # Mengecek apakah semua karakter input berupa angka bulat positif
            pilihan = int(teks)  # Mengubah teks angka menjadi tipe data int
            # Memeriksa apakah pilihan berada di rentang 1 sampai 7
            if validasi_pilihan(pilihan, 7):
                if pilihan == 7:  # Jika memilih Kembali
                    return None  # Mengembalikan None
                return pilihan  # Mengembalikan nomor rentang 1-6

        # Ditampilkan jika bukan angka atau di luar 1-7, lalu loop ulang
        print("❌ Input tidak valid! Masukkan angka 1-7.")


def check_harga(rentang: int, data: list) -> list:
    """Filter data berdasarkan nomor rentang harga.

    Pemetaan rentang: 1 = <10000, 2 = 10000-14999, 3 = 15000-19999,
    4 = 20000-24999, 5 = 25000-29999, 6 = >=30000.

    Return: list entri yang harganya masuk rentang; list kosong jika tidak ada.
    """
    hasil = []  # Sebagai list kosong untuk hasil saringan
    for item in data:  # Looping untuk setiap item dalam data
        # Buat ngambil nilai harga dalam item (harga dimasukin di urutan ke-4)
        harga = item[3]
        # Mengecek rentang dan harga apaka memenuhi salah satu syarat
        if rentang == 1 and harga < 10000:
            hasil.append(item)
        elif rentang == 2 and 10000 <= harga < 15000:
            hasil.append(item)
        elif rentang == 3 and 15000 <= harga < 20000:
            hasil.append(item)
        elif rentang == 4 and 20000 <= harga < 25000:
            hasil.append(item)
        elif rentang == 5 and 25000 <= harga < 30000:
            hasil.append(item)
        elif rentang == 6 and harga >= 30000:
            hasil.append(item)
    return hasil  # Mengembalikan item yang lolos, atau kosong jika tidak ada yang cocok


def penentuan_isi_piring() -> list[int] | None:
    """Tampilkan menu isi piring (1-4, bisa multiple) dan Kembali (5).

    Return: daftar nomor komponen yang dipilih (mis. [1, 4]), atau None jika
    user memilih Kembali.
    """
    while True:
        tampilkan_header("Penentuan Isi Piring")
        print("Pilihlah Isi Piringmu (Bisa Multiple)")
        print("1. Nasi")
        print("2. Protein hewani")
        print("3. Protein nabati")
        print("4. Sayur")
        print("5. Kembali")
        print()

        # Baca input dan tolak jika kosong
        teks = input("Masukkan pilihan (1-5) = ").strip()
        if teks == "":
            print("❌ Input tidak boleh kosong! Masukkan angka 1-5.\n")
            continue

        # Validasi setiap nomor: harus angka, rentang 1-5, dan tidak duplikat
        potongan = teks.split()
        pilihan_user: list[int] = []
        valid = True

        for item in potongan:
            if not item.isdigit():
                valid = False
                break

            angka = int(item)
            if not validasi_pilihan(angka, 5):
                valid = False
                break

            if angka in pilihan_user:
                valid = False
                break

            pilihan_user.append(angka)

        if not valid:
            print("❌ Input tidak valid! Masukkan angka 1-5 tanpa duplikasi.\n")
            continue

        # opsi 5 (Kembali): kembalikan None jika berdiri sendiri
        if 5 in pilihan_user:
            if len(pilihan_user) > 1:
                print("❌ Pilihan 5 (Kembali) tidak boleh digabung dengan pilihan lain.\n")
                continue
            return None

        return pilihan_user


def check_isi_piring(komponen: list[int], data: list) -> list:
    """Filter data sehingga semua komponen yang diminta bernilai True.

    Pemetaan komponen: 1 = nasi, 2 = protein hewani, 3 = protein nabati,
    4 = sayur (index 0-3 pada field gizi tiap entri).

    Return: list entri yang memenuhi semua komponen; list kosong jika tidak ada.
    """
    hasil = []

    for item in data:
        gizi = item[4]
        cocok = True

        for pilihan in komponen:
            if gizi[pilihan - 1] == False:
                cocok = False
                break

        if cocok:
            hasil.append(item)

    return hasil


def menampilkan_makanan(daftar_makanan: list) -> None:
    """Cetak daftar makanan bernomor mulai dari 1 dengan format empat field:
    Nama makanan, Harga, Tenant, Lokasi.

    Return: None.
    """
    for i, makanan in enumerate(daftar_makanan, start=1):
        print(f"{i}. {'Nama makanan':<12} : {makanan[2]}")
        print(f"   {'Harga':<12} : {makanan[3]}")
        print(f"   {'Tenant':<12} : {makanan[0]}")
        print(f"   {'Lokasi':<12} : {makanan[1]}")
        print()


def hasil_rekomendasi(daftar_makanan: list) -> bool:
    """Tampilkan hasil rekomendasi lalu tanyakan pemesanan untuk esok hari.

    Return: True jika user menjawab Y, False jika menjawab N.
    """
    # Membuat tampilan untuk hasil rekomendasi
    tampilkan_header("Hasil Rekomendasi")
    print("Berikut Beberapa Pilihan Makananmu:")
    print()
    # Menampilkan daftar rekomendasi makanan
    menampilkan_makanan(daftar_makanan)

    # Menerima inputan pemesanan esok dan validasi input
    while True:
        # untuk menghilangkan spasi dan mengubahnya menjadi upper case
        checkout = str(
            input("⚠️ Apakah Anda ingin memesan untuk besok (Y/N) ?")).strip().upper()
        if checkout == "Y":
            checkout = True
            return True
        if checkout == "N":
            return False
        # Peringatan yang muncul ketika input bukan Y atau N
        print("❌ Pilihan harus berupa Y/N!")


def im_feeling_lucky() -> bool:
    """Pilih satu makanan secara acak dari database, tampilkan, lalu tanyakan
    pemesanan untuk esok hari.

    Return: True jika user menjawab Y, False jika menjawab N.
    """
    global makanan_lucky_terpilih

    makanan_acak = random.choice(
        database)  # memilih satu makanan acak dari list database
    makanan_lucky_terpilih = makanan_acak
    # membuat tampilan output im feeling lucky
    tampilkan_header("I'm Feeling Lucky")
    print("Makanan siangmu kali ini adalah ........\n")
    # memanggil fungsi menampilkan makanan dengan makanan acak
    menampilkan_makanan([makanan_acak])
    while True:
        jawaban = input(
            "\n⚠️ Apakah Anda ingin memesan untuk besok (Y/N) ? ").strip().upper()
        if jawaban == "Y":
            return True
        if jawaban == "N":
            return False
        # Memberi tahu bahwa inputan tidak sesuai, dan mengulang loop
        print("❌ Input tidak valid! Masukkan Y atau N.")


def pemesanan() -> int | None:
    """Tampilkan lima slot waktu pengambilan (1-5) dan Kembali (6).

    Return: nomor slot 1-5, atau None jika user memilih Kembali.
    """
    tampilkan_header("Pemesanan Makanan")
    print("Pilih Waktu Pengambilan:")
    print("1. 9.00-10.00")
    print("2. 10.00-11.00")
    print("3. 11.00-12.00")
    print("4. 12.00-13.00")
    print("5. 13.00-14.00")
    print("6. Kembali")
    print()

    while True:
        teks = input("Masukkan pilihanmu (1-6) = ").strip()
        if not teks.isdigit():
            print("❌ Pilihan harus berupa angka 1-6.\n")
            continue

        pilihan = int(teks)
        if validasi_pilihan(pilihan, 5):
            return pilihan
        if pilihan == 6:
            return None
        print("❌ Pilihan di luar rentang! Masukkan angka 1-6.\n")


def konfirmasi_pemesanan(daftar_makanan: list) -> list:
    """Tampilkan pilihan makanan, konfirmasi satu per satu, dan boleh diulang.

    Return: list entri makanan yang dipesan; list kosong jika user tidak jadi.
    """
    pesanan: list = []

    while True:
        opsi_selesai = len(daftar_makanan) + 1

        tampilkan_header("Konfirmasi Pemesanan")
        print("Berikut makanan yang bisa Anda pesan:\n")
        menampilkan_makanan(daftar_makanan)
        print(f"{opsi_selesai}. Selesai memesan\n")

        teks = input(
            f"Pilih makanan yang ingin dipesan (1-{opsi_selesai}) = ").strip()
        if not teks.isdigit():
            print(f"❌ Input tidak valid! Masukkan angka 1-{opsi_selesai}.\n")
            continue

        pilihan = int(teks)
        if not validasi_pilihan(pilihan, opsi_selesai):
            print(
                f"❌ Pilihan di luar rentang! Masukkan angka 1-{opsi_selesai}.\n")
            continue

        if pilihan == opsi_selesai:
            return pesanan

        makanan = daftar_makanan[pilihan - 1]
        jeda_halaman()
        print("Makanan yang Anda pilih:\n")
        menampilkan_makanan([makanan])

        while True:
            jawaban = input(
                "⚠️ Apakah Anda yakin ingin memesan makanan ini (Y/N) ? ").strip().upper()
            if jawaban == "Y":
                pesanan.append(makanan)
                print("✅ Makanan ditambahkan ke pesanan.\n")
                break
            if jawaban == "N":
                print("❌ Pesanan dibatalkan. Silakan pilih makanan lain.\n")
                break
            print("❌ Pilihan harus berupa Y/N!")

        if jawaban == "Y":
            while True:
                ulang = input(
                    "⚠️ Apakah ingin memesan makanan lain (Y/N) ? ").strip().upper()
                if ulang == "Y":
                    break
                if ulang == "N":
                    return pesanan
                print("❌ Pilihan harus berupa Y/N!")


def konfirmasi_akhir_pemesanan(pesanan: list, slot: int) -> bool:
    """Tampilkan ringkasan pesanan dan minta konfirmasi terakhir.

    Return: True jika user mengonfirmasi pesanan, False jika dibatalkan.
    """
    daftar_slot = ["9.00-10.00", "10.00-11.00", "11.00-12.00",
                   "12.00-13.00", "13.00-14.00"]

    tampilkan_header("Konfirmasi Pemesanan")
    print("Ringkasan pesanan Anda:\n")
    menampilkan_makanan(pesanan)
    print(f"Waktu pengambilan : {daftar_slot[slot - 1]}\n")

    while True:
        jawaban = input("⚠️ Konfirmasi pemesanan ini (Y/N) ? ").strip().upper()
        if jawaban == "Y":
            return True
        if jawaban == "N":
            return False
        print("❌ Pilihan harus berupa Y/N!")
