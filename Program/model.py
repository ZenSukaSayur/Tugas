# =====================================================================
# FILE: model.py
# Logika Backend OOP - Sistem Reservasi Tiket Konser & Event
# =====================================================================

class TiketEvent:
    def __init__(self, nama_event, harga_dasar, kuota):
        self._nama_event = nama_event            # Protected (#)
        self._kuota = int(kuota)                 # Protected (#)
        self.__harga_dasar = float(harga_dasar)  # Private (-)

    # Getter & Setter resmi untuk atribut Private (__harga_dasar)
    def get_harga_dasar(self):
        return self.__harga_dasar

    def set_harga_dasar(self, harga_baru):
        if harga_baru <= 0:
            raise ValueError("Harga dasar harus lebih besar dari 0!")
        self.__harga_dasar = float(harga_baru)

    def tambah_kuota(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Tambahan kuota harus lebih besar dari 0!")
        self._kuota += int(jumlah)

    def kurangi_kuota(self, jumlah):
        if jumlah <= 0:
            raise ValueError("Jumlah tiket harus lebih besar dari 0!")
        if jumlah > self._kuota:
            raise ValueError(f"Kuota tidak cukup! Sisa kuota: {self._kuota}")
        self._kuota -= int(jumlah)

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
        self._nomor_kursi = nomor_kursi          # Protected (#)
        self._biaya_fasilitas = float(biaya_fasilitas)  # Protected (#)

    # Overriding: (harga dasar + biaya fasilitas) + pajak hiburan 15%
    def hitung_harga_satuan(self):
        subtotal = self.get_harga_dasar() + self._biaya_fasilitas
        return subtotal + (subtotal * 0.15)


class Pembeli:
    def __init__(self, nama, no_hp):
        self._nama = nama                        # Protected (#)
        self._no_hp = str(no_hp)                 # Protected (#)

    def lihatInfoEvent(self, daftar_tiket):
        print("\n=== DAFTAR INFO EVENT & KATEGORI TIKET ===")
        for kode, tiket in daftar_tiket.items():
            print(
                f"[{kode}] {tiket._nama_event} | "
                f"Harga Satuan: Rp{int(tiket.hitung_harga_satuan()):,} | "
                f"Sisa Kuota: {tiket._kuota}"
            )
        print("==========================================\n")

    def pesanTiket(self):
        if self._nama.strip() == "" or self._no_hp.strip() == "":
            raise ValueError("Nama dan No. HP pembeli wajib diisi!")
        if not self._no_hp.isdigit():
            raise ValueError("No. HP harus berupa angka!")
        return True

    def bayar(self, metode_pembayaran):
        if metode_pembayaran not in ["QRIS", "M-Banking", "Minimarket"]:
            raise ValueError("Metode pembayaran tidak valid!")
        return True

    def lihatRiwayat(self, daftar_order):
        print(f"\n=== RIWAYAT PEMESANAN ({self._nama}) ===")
        ditemukan = False
        for order in daftar_order:
            if order._pembeli._nama.lower() == self._nama.lower():
                print(
                    f"- {order._kode_booking} | {order._tiket._nama_event} "
                    f"({order._tiket.__class__.__name__} x{order._jumlah_tiket}) | "
                    f"Bayar: {order._metode_pembayaran} | Total: Rp{int(order._total_bayar):,}"
                )
                ditemukan = True
        if not ditemukan:
            print("Belum ada riwayat pemesanan untuk nama ini.")
        print("==========================================\n")


class OrderTiket:
    def __init__(self, kode_booking, pembeli, tiket, jumlah_tiket, metode_pembayaran):
        self._kode_booking = kode_booking        # Protected (#)
        self._pembeli = pembeli                  # Asosiasi ke Pembeli
        self._tiket = tiket                      # Asosiasi ke TiketEvent
        self._jumlah_tiket = int(jumlah_tiket)   # Protected (#)
        self._metode_pembayaran = metode_pembayaran  # Protected (#)
        self._total_bayar = 0.0                  # Protected (#)

    # Simulasi Overloading pada Class (seperti tes3.py & tes4.py)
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

    def cetak_etiket(self):
        self._tiket.kurangi_kuota(self._jumlah_tiket)
        print("\n==========================================")
        print("          E-TICKET KONSER & EVENT         ")
        print("==========================================")
        print(f"Kode Booking : {self._kode_booking}")
        print(f"Nama Pembeli : {self._pembeli._nama} ({self._pembeli._no_hp})")
        print(f"Nama Event   : {self._tiket._nama_event}")
        print(f"Kategori     : {self._tiket.__class__.__name__}")
        if isinstance(self._tiket, TiketReguler):
            print(f"Gate Masuk   : {self._tiket._gate_masuk}")
        elif isinstance(self._tiket, TiketVIP):
            print(f"Nomor Kursi  : {self._tiket._nomor_kursi}")
        print(f"Jumlah Tiket : {self._jumlah_tiket}")
        print(f"Metode Bayar : {self._metode_pembayaran}")
        print(f"Total Bayar  : Rp{int(self._total_bayar):,}")
        print("Status       : LUNAS")
        print("==========================================\n")


class AdminPengelola:
    def __init__(self, id_admin, nama_admin):
        self._id_admin = id_admin                # Protected (#)
        self._nama_admin = nama_admin            # Protected (#)

    def kelolaKuota(self, tiket, tambahan_kuota):
        tiket.tambah_kuota(tambahan_kuota)
        print(f"[ADMIN {self._nama_admin}] Kuota {tiket.__class__.__name__} ditambah {tambahan_kuota}. Sisa kuota: {tiket._kuota}")

    def ubahHargaTiket(self, tiket, harga_baru):
        tiket.set_harga_dasar(harga_baru)
        print(f"[ADMIN {self._nama_admin}] Harga dasar {tiket.__class__.__name__} diubah menjadi Rp{int(harga_baru):,}")

    def lihatLaporanTransaksi(self, daftar_order):
        print(f"\n=== LAPORAN TRANSAKSI (Admin: {self._nama_admin}) ===")
        if not daftar_order:
            print("Belum ada transaksi masuk.")
        else:
            total_pendapatan = 0
            for i, order in enumerate(daftar_order, start=1):
                print(
                    f"{i}. [{order._kode_booking}] {order._pembeli._nama} - "
                    f"{order._tiket.__class__.__name__} x{order._jumlah_tiket} "
                    f"({order._metode_pembayaran}) = Rp{int(order._total_bayar):,}"
                )
                total_pendapatan += order._total_bayar
            print(f"Total Pendapatan: Rp{int(total_pendapatan):,}")
        print("==========================================\n")


# ---------------------------------------------------------------------
# PENGUJIAN POLIMORFISME (OVERRIDING & OVERLOADING) PADA CLASS (TAHAP 2)
# ---------------------------------------------------------------------
if __name__ == "__main__":
    # 1. Uji Overriding (seperti tes.py & tes2.py)
    t_dasar = TiketEvent("Soundfest", 250000, 10)
    t_reg = TiketReguler("Soundfest", 250000, 10)
    t_vip = TiketVIP("Soundfest", 250000, 10)

    print("=== UJI METHOD OVERRIDING ===")
    print("Harga TiketEvent (Induk) :", t_dasar.hitung_harga_satuan())
    print("Harga TiketReguler       :", t_reg.hitung_harga_satuan())
    print("Harga TiketVIP           :", t_vip.hitung_harga_satuan())

    # 2. Uji Simulasi Overloading (seperti tes3.py & tes4.py)
    p1 = Pembeli("Haidar", "08123456789")
    order_uji = OrderTiket("TIX-UJI", p1, t_reg, 2, "QRIS")

    print("\n=== UJI SIMULASI OVERLOADING ===")
    print("Tanpa tambahan/promo     :", order_uji.hitung_total_bayar())
    print("Hanya merchandise        :", order_uji.hitung_total_bayar(75000))
    print("Hanya diskon promo       :", order_uji.hitung_total_bayar(diskon_promo=30000))
    print("Merchandise + Promo      :", order_uji.hitung_total_bayar(75000, 30000))