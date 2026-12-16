# =====================================================================
# FILE: model.py
# Logika Backend OOP - Sistem Reservasi Tiket Konser & Event
# =====================================================================

import random


def generate_kode_booking():
    """Menghasilkan kode booking acak (contoh: TIX-4829) untuk cetak tiket di lokasi."""
    return f"TIX-{random.randint(1000, 9999)}"


class TiketEvent:
    def __init__(
            self, 
            nama_event:str, 
            harga_dasar:int, 
            kuota:int
        ) -> None:

        
        if (
            (nama_event is None)
              or 
            (str(nama_event).strip() == "")
        ):
            raise ValueError("Nama event tidak boleh kosong!")

            
        if (
            (harga_dasar is None)
             or 
            (str(harga_dasar).strip() == "")
             or 
            (kuota is None)
             or 
            (str(kuota).strip() == "")
        ):
            raise ValueError("Harga dasar dan kuota tidak boleh kosong!")
        

        harga_float = float(harga_dasar)
        kuota_int = int(kuota)

        if harga_float <= 0:
            raise ValueError("Harga dasar harus lebih besar dari 0!")

        
        if kuota_int < 0:
            raise ValueError("Kuota tidak boleh negatif!")

        

        self.nama_event = str(nama_event)        # Public (+)
        self._kuota = kuota_int                  # Protected (#)
        self.__harga_dasar = harga_float         # Private (-)

    # Getter dan Setter resmi untuk atribut Private (__harga_dasar)
    def get_harga_dasar(self) -> float:
        return self.__harga_dasar
    

    def set_harga_dasar(self, harga_baru: float):
        if (
            (harga_baru is None)
             or 
            (str(harga_baru).strip() == "")
        ):
            raise ValueError("Harga dasar tidak boleh kosong!")

        
        harga_float = float(harga_baru)
        if harga_float <= 0:
            raise ValueError("Harga dasar harus lebih besar dari 0!")

        
        self.__harga_dasar = harga_float


    def tambah_kuota(self, jumlah: int):
        if (
            (jumlah is None)
             or 
            (str(jumlah).strip() == "")
        ):
            raise ValueError("Tambahan kuota tidak boleh kosong!")

        
        jumlah_int = int(jumlah)

        if jumlah_int <= 0:
            raise ValueError("Tambahan kuota harus lebih besar dari 0!")

        
        self._kuota += jumlah_int


    def kurangi_kuota(self, jumlah: int):
        if (
            (jumlah is None) 
            or 
            (str(jumlah).strip() == "")
        ):
            
            raise ValueError("Jumlah tiket tidak boleh kosong!")
        jumlah_int = int(jumlah)


        if jumlah_int <= 0:
            raise ValueError("Jumlah tiket harus lebih besar dari 0!")

        
        if jumlah_int > self._kuota:
            raise ValueError(f"Kuota tiket tidak cukup! Sisa kuota: {self._kuota}")

        
        self._kuota -= jumlah_int

    # Method dasar yang akan di-override oleh subclass
    def hitung_harga_satuan(self):
        return self.__harga_dasar


class TiketReguler(TiketEvent):
    def __init__(
            self, 
            nama_event:str, 
            harga_dasar:int, 
            kuota:int, 
            gate_masuk:str="Gate Umum A"
        ):
        super().__init__(nama_event, harga_dasar, kuota)
        self._gate_masuk = gate_masuk            # Protected (#)

    # Overriding: harga dasar + pajak hiburan 10%
    def hitung_harga_satuan(self):
        harga = self.get_harga_dasar()
        return harga + (harga * 0.10)


class TiketVIP(TiketEvent):
    def __init__(
            self, 
            nama_event:str, 
            harga_dasar:float, 
            kuota:int, 
            nomor_kursi:str="VIP-01", 
            biaya_fasilitas:float=150000
        ) -> None:

        super().__init__(nama_event, harga_dasar, kuota)

        if (
            (biaya_fasilitas is None) 
            or 
            (str(biaya_fasilitas).strip() == "")
        ):
            raise ValueError("Biaya fasilitas tidak boleh kosong!")

        
        fasilitas_float = float(biaya_fasilitas)


        if fasilitas_float < 0:
            raise ValueError("Biaya fasilitas tidak boleh negatif!")

        self._nomor_kursi = nomor_kursi          # Protected (#)
        self._biaya_fasilitas = fasilitas_float  # Protected (#)



    # Overriding: (harga dasar + biaya fasilitas) + pajak hiburan 15%
    def hitung_harga_satuan(self):
        subtotal = self.get_harga_dasar() + self._biaya_fasilitas
        return subtotal + (subtotal * 0.15)


class Pembeli:
    def __init__(
            self, 
            nama:str, 
            no_hp:str
        ) -> None:
        self._nama = "" if nama is None else str(nama).strip()       # Protected (#)
        self._no_hp = "" if no_hp is None else str(no_hp).strip()    # Protected (#)


    def lihatInfoEvent(
            self, 
            daftar_tiket:dict,
            daftar_merch:dict=None
        )-> None:
        
        print("\n=== DAFTAR INFO EVENT & KATEGORI TIKET ===")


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
        if self._nama == "":
            raise ValueError("Nama pembeli tidak boleh kosong!")

        
        if self._no_hp == "":
            raise ValueError("No. HP tidak boleh kosong!")

        
        if not self._no_hp.isdigit():
            raise ValueError("No. HP harus berupa angka!")

        
        return True
    

    def bayar(self, metode_pembayaran:str):
        if metode_pembayaran not in ["QRIS", "M-Banking", "Minimarket"]:
            raise ValueError("Metode pembayaran tidak valid!")

        return True
    

    def lihatRiwayat(self, daftar_order):

        print(f"\n=== RIWAYAT PEMESANAN ({self._nama}) ===")

        ditemukan = False
        for order in daftar_order:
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
    def __init__(
            self, 
            kode_booking:str, 
            pembeli:Pembeli, 
            tiket:TiketEvent, 
            jumlah_tiket:int, 
            metode_pembayaran:str
        ) -> None:

        if (
            (jumlah_tiket is None) 
            or 
            (str(jumlah_tiket).strip() == "")
        ):
            raise ValueError("Jumlah tiket tidak boleh kosong!")

        
        jumlah_int = int(jumlah_tiket)

        if jumlah_int <= 0:
            raise ValueError("Jumlah tiket harus lebih besar dari 0!")
        

        self._kode_booking = str(kode_booking)       # Protected (#)
        self._pembeli = pembeli                      # Asosiasi ke Pembeli
        self._tiket = tiket                          # Asosiasi ke TiketEvent
        self._jumlah_tiket = jumlah_int              # Protected (#)
        self._metode_pembayaran = metode_pembayaran  # Protected (#)
        self._total_bayar = 0.0                      # Protected (#)

    # Simulasi Overloading pada Class (menggunakan default parameter)
    def hitung_total_bayar(self, biaya_merch:float=None, diskon_promo:float=None)-> float:
        harga_tiket = self._tiket.hitung_harga_satuan() * self._jumlah_tiket

        if (
            (biaya_merch is not None)
            and 
            (diskon_promo is not None)
        ):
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

    def cetak_etiket(self, daftar_merch:dict=None, pesanan_merch:dict=None)-> None:
        # 1. Validasi stok merchandise sebelum mengurangi kuota tiket
        if (
            (daftar_merch is not None) 
            and 
            (pesanan_merch is not None)
        ):
            for nama_item, qty in pesanan_merch.items():
                if qty > daftar_merch[nama_item]["stok"]:
                    raise ValueError(
                        f"Stok {nama_item} tidak cukup! Sisa stok: {daftar_merch[nama_item]['stok']}"
                    )
                

        # 2. Kurangi kuota tiket (sekaligus cek kecukupan kuota)
        self._tiket.kurangi_kuota(self._jumlah_tiket)

        # 3. Kurangi stok merchandise jika ada pesanan merchandise
        rincian_merch = "-"
        if (
            (daftar_merch is not None) 
            and 
            (pesanan_merch is not None)
        ):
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
        tiket.tambah_kuota(tambahan_kuota)
        print(
            f"[ADMIN {self._nama_admin}] Kuota {tiket.nama_event} "
            f"({tiket.__class__.__name__}) ditambah {tambahan_kuota}. Sisa kuota: {tiket._kuota}"
        )


    def ubahHargaTiket(self, tiket, harga_baru):
        tiket.set_harga_dasar(harga_baru)
        print(
            f"[ADMIN {self._nama_admin}] Harga dasar {tiket.nama_event} "
            f"({tiket.__class__.__name__}) diubah menjadi Rp{int(harga_baru):,}"
        )


    def kelolaStokMerch(
            self, 
            daftar_merch:dict, 
            nama_merch:str, 
            tambahan_stok:float
        )-> None:

        if (
            (tambahan_stok is None) 
            or (str(tambahan_stok).strip() == "")
        ):
            raise ValueError("Tambahan stok tidak boleh kosong!")

        
        stok_int = int(tambahan_stok)
        if stok_int <= 0:
            raise ValueError("Tambahan stok harus lebih besar dari 0!")

        

        daftar_merch[nama_merch]["stok"] += stok_int
        print(
            f"[ADMIN {self._nama_admin}] Stok {nama_merch} ditambah {stok_int}. "
            f"Sisa stok: {daftar_merch[nama_merch]['stok']}"
        )

    def lihatLaporanTransaksi(self, daftar_order:list)-> None:

        print(f"\n=== LAPORAN TRANSAKSI (Admin: {self._nama_admin}) ===")

        if not daftar_order:
            print("Belum ada transaksi masuk.")
        else:
            total_pendapatan = 0
            for nomor, order in enumerate(daftar_order, start=1):
                print(
                    f"{nomor}. [{order._kode_booking}] {order._pembeli._nama} - "
                    f"{order._tiket.nama_event} ({order._tiket.__class__.__name__} x{order._jumlah_tiket}) "
                    f"({order._metode_pembayaran}) = Rp{int(order._total_bayar):,}"
                )

                total_pendapatan += order._total_bayar

            print(f"Total Pendapatan: Rp{int(total_pendapatan):,}")

        print("==========================================\n")


# ---------------------------------------------------------------------
# PENGUJIAN POLIMORFISME (OVERRIDING & OVERLOADING) PADA CLASS
# ---------------------------------------------------------------------
if __name__ == "__main__":
    t_dasar = TiketEvent(
        nama_event="Soundfest Yogyakarta 2026", 
        harga_dasar=250000, 
        kuota=10
    )
    t_reg = TiketReguler(
        nama_event="Soundfest Yogyakarta 2026", 
        harga_dasar=250000, 
        kuota=10
    )
    t_vip = TiketVIP(
        nama_event="Soundfest Yogyakarta 2026", 
        harga_dasar=250000, 
        kuota=10
    )

    print("=== UJI ACCESS MODIFIER & OVERRIDING ===")
    print("Public nama_event        :", t_reg.nama_event)
    print("Protected _kuota         :", t_reg._kuota)
    print("Private __harga_dasar    :", t_reg.get_harga_dasar())
    print("Harga TiketEvent (Induk) :", t_dasar.hitung_harga_satuan())
    print("Harga TiketReguler       :", t_reg.hitung_harga_satuan())
    print("Harga TiketVIP           :", t_vip.hitung_harga_satuan())

    p1 = Pembeli("Haidar", "081234567890")
    p1.pesanTiket()
    kode_uji = generate_kode_booking()
    order_uji = OrderTiket(kode_uji, p1, t_reg, 2, "QRIS")

    print("\n=== UJI SIMULASI OVERLOADING ===")
    print("Kode Booking Acak        :", kode_uji)
    print("Tanpa tambahan/promo     :", order_uji.hitung_total_bayar())
    print("Hanya merchandise        :", order_uji.hitung_total_bayar(75000))
    print("Hanya diskon promo       :", order_uji.hitung_total_bayar(diskon_promo=30000))
    print("Merchandise + Promo      :", order_uji.hitung_total_bayar(75000, 30000))