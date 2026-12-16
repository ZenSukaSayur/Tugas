# =====================================================================
# FILE: model.py
# Logika Backend OOP - Sistem Reservasi Tiket Konser & Event
# =====================================================================

import math
import random


def generate_kode_booking(daftar_order=None):
    """Menghasilkan kode booking acak unik (contoh: TIX-4829) untuk cetak tiket di lokasi."""
    kode_terpakai = set()
    if daftar_order is not None:
        for order in daftar_order:
            if order is not None and hasattr(order, "_kode_booking"):
                kode_terpakai.add(order._kode_booking)

    while True:
        angka_acak = random.randint(1000, 9999)
        kode_baru = f"TIX-{angka_acak}"
        if kode_baru not in kode_terpakai:
            return kode_baru


def validasi_no_hp(no_hp):
    """Validasi nomor seluler Indonesia: awalan 08 / +62 / 62, panjang 10-13 digit."""
    if no_hp is None:
        raise ValueError("No. HP tidak boleh kosong!")

    nomor = str(no_hp).strip()
    if nomor == "":
        raise ValueError("No. HP tidak boleh kosong!")

    if nomor.startswith("+62"):
        nomor = "0" + nomor[3:]
    elif nomor.startswith("62"):
        nomor = "0" + nomor[2:]

    if not nomor.isdigit():
        raise ValueError("No. HP harus berupa angka!")
    if not nomor.startswith("08"):
        raise ValueError("No. HP harus diawali 08 atau +62!")
    if len(nomor) < 10 or len(nomor) > 13:
        raise ValueError("Panjang No. HP harus 10 sampai 13 digit!")

    return nomor


class TiketEvent:
    def __init__(self, nama_event, harga_dasar, kuota):
        if nama_event is None or str(nama_event).strip() == "":
            raise ValueError("Nama event tidak boleh kosong!")
        if harga_dasar is None or kuota is None:
            raise ValueError("Harga dasar dan kuota tidak boleh kosong!")

        try:
            harga_float = float(harga_dasar)
            kuota_int = int(kuota)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("Harga dasar dan kuota harus berupa angka valid!")

        if not math.isfinite(harga_float) or harga_float <= 0:
            raise ValueError("Harga dasar harus angka valid lebih besar dari 0!")
        if kuota_int < 0:
            raise ValueError("Kuota tidak boleh negatif!")

        self.nama_event = str(nama_event)        # Public (+)
        self._kuota = kuota_int                  # Protected (#)
        self.__harga_dasar = harga_float         # Private (-)

    # Getter dan Setter resmi untuk atribut Private (__harga_dasar)
    def get_harga_dasar(self):
        return self.__harga_dasar

    def set_harga_dasar(self, harga_baru):
        if harga_baru is None:
            raise ValueError("Harga dasar tidak boleh kosong!")
        try:
            harga_float = float(harga_baru)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("Harga dasar harus berupa angka valid!")

        if not math.isfinite(harga_float) or harga_float <= 0:
            raise ValueError("Harga dasar harus angka valid lebih besar dari 0!")
        self.__harga_dasar = harga_float

    def tambah_kuota(self, jumlah):
        if jumlah is None:
            raise ValueError("Tambahan kuota tidak boleh kosong!")
        try:
            jumlah_int = int(jumlah)
        except (ValueError, TypeError):
            raise ValueError("Tambahan kuota harus berupa angka bulat!")

        if jumlah_int <= 0:
            raise ValueError("Tambahan kuota harus lebih besar dari 0!")
        self._kuota += jumlah_int

    def kurangi_kuota(self, jumlah):
        if jumlah is None:
            raise ValueError("Jumlah tiket tidak boleh kosong!")
        try:
            jumlah_int = int(jumlah)
        except (ValueError, TypeError):
            raise ValueError("Jumlah tiket harus berupa angka bulat!")

        if jumlah_int <= 0:
            raise ValueError("Jumlah tiket harus lebih besar dari 0!")
        if jumlah_int > self._kuota:
            raise ValueError(f"Kuota tiket tidak cukup! Sisa kuota: {self._kuota}")
        self._kuota -= jumlah_int

    # Method dasar yang akan di-override oleh subclass
    def hitung_harga_satuan(self):
        return self.__harga_dasar


class TiketReguler(TiketEvent):
    def __init__(self, nama_event, harga_dasar, kuota, gate_masuk="Gate Umum A"):
        super().__init__(nama_event, harga_dasar, kuota)
        self._gate_masuk = gate_masuk            # Protected (#)

    # Overriding: harga dasar + pajak hiburan 10%
    def hitung_harga_satuan(self):
        harga = self.get_harga_dasar()
        return harga + (harga * 0.10)


class TiketVIP(TiketEvent):
    def __init__(self, nama_event, harga_dasar, kuota, nomor_kursi="VIP-01", biaya_fasilitas=150000):
        super().__init__(nama_event, harga_dasar, kuota)
        if biaya_fasilitas is None:
            raise ValueError("Biaya fasilitas tidak boleh kosong!")
        try:
            fasilitas_float = float(biaya_fasilitas)
        except (ValueError, TypeError, OverflowError):
            raise ValueError("Biaya fasilitas harus berupa angka valid!")
        if not math.isfinite(fasilitas_float) or fasilitas_float < 0:
            raise ValueError("Biaya fasilitas tidak valid!")

        self._nomor_kursi = nomor_kursi          # Protected (#)
        self._biaya_fasilitas = fasilitas_float  # Protected (#)

    # Overriding: (harga dasar + biaya fasilitas) + pajak hiburan 15%
    def hitung_harga_satuan(self):
        subtotal = self.get_harga_dasar() + self._biaya_fasilitas
        return subtotal + (subtotal * 0.15)


class Pembeli:
    def __init__(self, nama, no_hp):
        self._nama = "" if nama is None else str(nama)       # Protected (#)
        self._no_hp = "" if no_hp is None else str(no_hp)    # Protected (#)

    def lihatInfoEvent(self, daftar_tiket, daftar_merch=None):
        print("\n=== DAFTAR INFO EVENT & KATEGORI TIKET ===")
        if not daftar_tiket:
            print("Belum ada data tiket event tersedia.")
        else:
            for kode, tiket in daftar_tiket.items():
                print(
                    f"[{kode}] {tiket.nama_event} | "
                    f"Harga Satuan: Rp{int(tiket.hitung_harga_satuan()):,} | "
                    f"Sisa Kuota: {tiket._kuota}"
                )

        if daftar_merch is not None:
            print("\n=== DAFTAR STOK & HARGA MERCHANDISE ===")
            for nama_item, detail in daftar_merch.items():
                print(
                    f"- {nama_item} | Harga: Rp{int(detail['harga']):,} | "
                    f"Sisa Stok: {detail['stok']}"
                )
        print("==========================================\n")

    def pesanTiket(self):
        if self._nama.strip() == "":
            raise ValueError("Nama pembeli wajib diisi!")
        self._no_hp = validasi_no_hp(self._no_hp)
        return True

    def bayar(self, metode_pembayaran):
        if metode_pembayaran not in ["QRIS", "M-Banking", "Minimarket"]:
            raise ValueError("Metode pembayaran tidak valid!")
        return True

    def lihatRiwayat(self, daftar_order):
        print(f"\n=== RIWAYAT PEMESANAN ({self._nama}) ===")
        ditemukan = False
        for order in daftar_order:
            if order is None:
                continue
            if order._pembeli._nama.lower() == self._nama.lower():
                print(
                    f"- Kode Booking: {order._kode_booking} | {order._tiket.nama_event} "
                    f"({order._tiket.__class__.__name__} x{order._jumlah_tiket}) | "
                    f"Bayar: {order._metode_pembayaran} | Total: Rp{int(order._total_bayar):,}"
                )
                ditemukan = True
        if not ditemukan:
            print("Belum ada riwayat pemesanan untuk nama ini.")
        print("==========================================\n")


class OrderTiket:
    def __init__(self, kode_booking, pembeli, tiket, jumlah_tiket, metode_pembayaran):
        if not isinstance(pembeli, Pembeli):
            raise ValueError("Objek pembeli tidak valid!")
        if not isinstance(tiket, TiketEvent):
            raise ValueError("Objek tiket event tidak valid!")
        if jumlah_tiket is None:
            raise ValueError("Jumlah tiket tidak boleh kosong!")

        try:
            jumlah_int = int(jumlah_tiket)
        except (ValueError, TypeError):
            raise ValueError("Jumlah tiket harus berupa angka bulat!")

        if jumlah_int <= 0:
            raise ValueError("Jumlah tiket harus lebih besar dari 0!")

        self._kode_booking = str(kode_booking)   # Protected (#)
        self._pembeli = pembeli                  # Asosiasi ke Pembeli
        self._tiket = tiket                      # Asosiasi ke TiketEvent
        self._jumlah_tiket = jumlah_int          # Protected (#)
        self._metode_pembayaran = metode_pembayaran  # Protected (#)
        self._total_bayar = 0.0                  # Protected (#)

    # Simulasi Overloading pada Class
    def hitung_total_bayar(self, biaya_merch=None, diskon_promo=None):
        harga_tiket = self._tiket.hitung_harga_satuan() * self._jumlah_tiket

        if biaya_merch is not None and diskon_promo is not None:
            total = harga_tiket + biaya_merch - diskon_promo
        elif biaya_merch is not None:
            total = harga_tiket + biaya_merch
        elif diskon_promo is not None:
            total = harga_tiket - diskon_promo
        else:
            total = harga_tiket

        if total < 0:
            total = 0.0
        self._total_bayar = total
        return self._total_bayar

    def cetak_etiket(self, daftar_merch=None, pesanan_merch=None):
        # 1. Validasi stok merchandise terlebih dahulu sebelum mengurangi kuota tiket
        if daftar_merch is not None and pesanan_merch:
            for nama_item, qty in pesanan_merch.items():
                if nama_item not in daftar_merch:
                    raise ValueError(f"Merchandise '{nama_item}' tidak tersedia!")
                if qty > daftar_merch[nama_item]["stok"]:
                    raise ValueError(
                        f"Stok {nama_item} tidak cukup! Sisa stok: {daftar_merch[nama_item]['stok']}"
                    )

        # 2. Kurangi kuota tiket (sekaligus memvalidasi sisa kuota tiket)
        self._tiket.kurangi_kuota(self._jumlah_tiket)

        # 3. Kurangi stok merchandise jika ada pesanan merchandise
        rincian_merch = "-"
        if daftar_merch is not None and pesanan_merch:
            daftar_item_beli = []
            for nama_item, qty in pesanan_merch.items():
                daftar_merch[nama_item]["stok"] -= qty
                daftar_item_beli.append(f"{nama_item} (x{qty})")
            rincian_merch = ", ".join(daftar_item_beli)

        print("\n==========================================")
        print("          E-TICKET KONSER & EVENT         ")
        print("==========================================")
        print(f"Kode Booking : {self._kode_booking}")
        print(f"Nama Pembeli : {self._pembeli._nama} ({self._pembeli._no_hp})")
        print(f"Nama Event   : {self._tiket.nama_event}")
        print(f"Kategori     : {self._tiket.__class__.__name__}")
        if isinstance(self._tiket, TiketReguler):
            print(f"Gate Masuk   : {self._tiket._gate_masuk}")
        elif isinstance(self._tiket, TiketVIP):
            print(f"Nomor Kursi  : {self._tiket._nomor_kursi}")
        print(f"Jumlah Tiket : {self._jumlah_tiket}")
        print(f"Merchandise  : {rincian_merch}")
        print(f"Metode Bayar : {self._metode_pembayaran}")
        print(f"Total Bayar  : Rp{int(self._total_bayar):,}")
        print("Status       : LUNAS (Gunakan Kode Booking untuk cetak tiket di lokasi)")
        print("==========================================\n")


class AdminPengelola:
    def __init__(self, id_admin, nama_admin):
        self._id_admin = id_admin                # Protected (#)
        self._nama_admin = nama_admin            # Protected (#)

    def kelolaKuota(self, tiket, tambahan_kuota):
        if not isinstance(tiket, TiketEvent):
            raise ValueError("Objek tiket tidak valid!")
        tiket.tambah_kuota(tambahan_kuota)
        print(
            f"[ADMIN {self._nama_admin}] Kuota {tiket.nama_event} "
            f"({tiket.__class__.__name__}) ditambah {tambahan_kuota}. Sisa kuota: {tiket._kuota}"
        )

    def ubahHargaTiket(self, tiket, harga_baru):
        if not isinstance(tiket, TiketEvent):
            raise ValueError("Objek tiket tidak valid!")
        tiket.set_harga_dasar(harga_baru)
        print(
            f"[ADMIN {self._nama_admin}] Harga dasar {tiket.nama_event} "
            f"({tiket.__class__.__name__}) diubah menjadi Rp{int(harga_baru):,}"
        )

    def kelolaStokMerch(self, daftar_merch, nama_merch, tambahan_stok):
        if daftar_merch is None or nama_merch not in daftar_merch:
            raise ValueError("Item merchandise tidak ditemukan!")
        if tambahan_stok is None:
            raise ValueError("Tambahan stok tidak boleh kosong!")
        try:
            stok_int = int(tambahan_stok)
        except (ValueError, TypeError):
            raise ValueError("Tambahan stok harus berupa angka bulat!")
        if stok_int <= 0:
            raise ValueError("Tambahan stok harus lebih besar dari 0!")

        daftar_merch[nama_merch]["stok"] += stok_int
        print(
            f"[ADMIN {self._nama_admin}] Stok {nama_merch} ditambah {stok_int}. "
            f"Sisa stok: {daftar_merch[nama_merch]['stok']}"
        )

    def lihatLaporanTransaksi(self, daftar_order):
        print(f"\n=== LAPORAN TRANSAKSI (Admin: {self._nama_admin}) ===")
        if not daftar_order:
            print("Belum ada transaksi masuk.")
        else:
            total_pendapatan = 0
            nomor = 1
            for order in daftar_order:
                if order is None or not isinstance(order, OrderTiket):
                    continue
                print(
                    f"{nomor}. [{order._kode_booking}] {order._pembeli._nama} - "
                    f"{order._tiket.nama_event} ({order._tiket.__class__.__name__} x{order._jumlah_tiket}) "
                    f"({order._metode_pembayaran}) = Rp{int(order._total_bayar):,}"
                )
                total_pendapatan += order._total_bayar
                nomor += 1
            if nomor == 1:
                print("Belum ada transaksi valid.")
            else:
                print(f"Total Pendapatan: Rp{int(total_pendapatan):,}")
        print("==========================================\n")


# ---------------------------------------------------------------------
# PENGUJIAN POLIMORFISME (OVERRIDING & OVERLOADING) PADA CLASS
# ---------------------------------------------------------------------
if __name__ == "__main__":
    t_dasar = TiketEvent("Soundfest Yogyakarta 2026", 250000, 10)
    t_reg = TiketReguler("Soundfest Yogyakarta 2026", 250000, 10)
    t_vip = TiketVIP("Soundfest Yogyakarta 2026", 250000, 10)

    print("=== UJI ACCESS MODIFIER & OVERRIDING ===")
    print("Public nama_event        :", t_reg.nama_event)
    print("Protected _kuota         :", t_reg._kuota)
    print("Private __harga_dasar    :", t_reg.get_harga_dasar())
    print("Harga TiketEvent (Induk) :", t_dasar.hitung_harga_satuan())
    print("Harga TiketReguler       :", t_reg.hitung_harga_satuan())
    print("Harga TiketVIP           :", t_vip.hitung_harga_satuan())

    p1 = Pembeli("Haidar", "+6281234567890")
    p1.pesanTiket()
    kode_uji = generate_kode_booking()
    order_uji = OrderTiket(kode_uji, p1, t_reg, 2, "QRIS")

    print("\n=== UJI SIMULASI OVERLOADING ===")
    print("Kode Booking Acak        :", kode_uji)
    print("Tanpa tambahan/promo     :", order_uji.hitung_total_bayar())
    print("Hanya merchandise        :", order_uji.hitung_total_bayar(75000))
    print("Hanya diskon promo       :", order_uji.hitung_total_bayar(diskon_promo=30000))
    print("Merchandise + Promo      :", order_uji.hitung_total_bayar(75000, 30000))