# =====================================================================
# FILE: main_gui.py
# Antarmuka Grafis (Tkinter GUI) - Sistem Reservasi Tiket Konser & Event
# =====================================================================

import tkinter as tk
from tkinter import messagebox
from typing import Dict, List, Union

from model import (
    TiketReguler,
    TiketVIP,
    Pembeli,
    OrderTiket,
    AdminPengelola,
    generate_kode_booking,
)


# ---------------------------------------------------------------------
# CLASS GUI 1: KHUSUS PEMBELI
# ---------------------------------------------------------------------
class GuiPembeli:
    def __init__(
        self,
        root: tk.Tk,
        daftar_tiket: Dict[str, Union[TiketReguler, TiketVIP]],
        daftar_merch: Dict[str, Dict[str, int]],
        riwayat_order: List[OrderTiket]
    ) -> None:
        self.root = root
        self.daftar_tiket = daftar_tiket
        self.daftar_merch = daftar_merch
        self.riwayat_order = riwayat_order

        self.root.title("Aplikasi Pembeli - Reservasi Tiket Konser & Event")
        self.root.geometry("475x520")

        tk.Label(
            master=root,
            text="FORM PEMESANAN TIKET EVENT",
            font=("Arial", 12, "bold")
        ).grid(
            row=0,
            column=0,
            columnspan=2,
            pady=10
        )

        # Input Data Pembeli
        tk.Label(root, text="Nama Pembeli:").grid(
            row=1,
            column=0,
            sticky="w",
            padx=15,
            pady=5
        )
        self.entry_nama = tk.Entry(root, width=32)
        self.entry_nama.grid(
            row=1,
            column=1,
            sticky="w",
            padx=10,
            pady=5
        )

        tk.Label(root, text="No. HP:").grid(
            row=2,
            column=0,
            sticky="w",
            padx=15,
            pady=5
        )
        self.entry_hp = tk.Entry(root, width=32)
        self.entry_hp.grid(
            row=2,
            column=1,
            sticky="w",
            padx=10,
            pady=5
        )

        # Pilih Event Konser (> 1 Event)
        tk.Label(root, text="Pilih Event:").grid(
            row=3,
            column=0,
            sticky="nw",
            padx=15,
            pady=5
        )
        self.event_pilihan = tk.StringVar(value="Soundfest Yogyakarta 2026")
        frame_event = tk.Frame(root)
        frame_event.grid(
            row=3,
            column=1,
            sticky="w",
            padx=10
        )
        tk.Radiobutton(
            frame_event,
            text="Soundfest Yogyakarta 2026",
            variable=self.event_pilihan,
            value="Soundfest Yogyakarta 2026",
        ).pack(anchor="w")
        tk.Radiobutton(
            frame_event,
            text="Jogja Indie Night 2026",
            variable=self.event_pilihan,
            value="Jogja Indie Night 2026",
        ).pack(anchor="w")

        tk.Label(root, text="Jumlah Tiket:").grid(
            row=4,
            column=0,
            sticky="w",
            padx=15,
            pady=5
        )
        self.entry_jumlah = tk.Entry(root, width=32)
        self.entry_jumlah.grid(
            row=4,
            column=1,
            sticky="w",
            padx=10,
            pady=5
        )

        # Kategori Tiket (Radiobutton)
        tk.Label(root, text="Kategori Tiket:").grid(
            row=5,
            column=0,
            sticky="nw",
            padx=15,
            pady=5
        )
        self.kategori = tk.StringVar(value="REG")
        frame_kat = tk.Frame(root)
        frame_kat.grid(
            row=5,
            column=1,
            sticky="w",
            padx=10
        )
        tk.Radiobutton(
            master=frame_kat,
            text="Tiket Reguler",
            variable=self.kategori,
            value="REG"
        ).pack(anchor="w")
        tk.Radiobutton(
            master=frame_kat,
            text="Tiket VIP",
            variable=self.kategori,
            value="VIP"
        ).pack(anchor="w")

        # Pemilihan Merchandise: Checkbox + Kolom Jumlah
        tk.Label(master=root, text="Merchandise:").grid(
            row=6,
            column=0,
            sticky="nw",
            padx=15,
            pady=5
        )
        self.merch_kaos = tk.IntVar()
        self.merch_lanyard = tk.IntVar()
        frame_merch = tk.Frame(master=root)
        frame_merch.grid(
            row=6,
            column=1,
            sticky="w",
            padx=10
        )

        tk.Checkbutton(
            master=frame_merch,
            text="Kaos Konser (Rp75.000) | Qty:",
            variable=self.merch_kaos
        ).grid(
            row=0,
            column=0,
            sticky="w"
        )
        self.entry_qty_kaos = tk.Entry(frame_merch, width=5)
        self.entry_qty_kaos.insert(0, "1")
        self.entry_qty_kaos.grid(
            row=0,
            column=1,
            padx=5
        )

        tk.Checkbutton(
            master=frame_merch,
            text="Lanyard & Stiker (Rp25.000) | Qty:",
            variable=self.merch_lanyard
        ).grid(
            row=1,
            column=0,
            sticky="w"
        )
        self.entry_qty_lanyard = tk.Entry(frame_merch, width=5)
        self.entry_qty_lanyard.insert(0, "1")
        self.entry_qty_lanyard.grid(
            row=1,
            column=1,
            padx=5
        )

        # Input Kode Promo dengan Nilai Default (Bisa Dihapus Jika Tidak Pakai)
        tk.Label(root, text="Kode Promo:").grid(
            row=7,
            column=0,
            sticky="w",
            padx=15,
            pady=5
        )
        self.entry_promo = tk.Entry(root, width=32)
        self.entry_promo.insert(0, "HEMAT30")
        self.entry_promo.grid(
            row=7,
            column=1,
            sticky="w",
            padx=10,
            pady=5
        )

        # Metode Pembayaran (Radiobutton)
        tk.Label(root, text="Metode Bayar:").grid(
            row=8,
            column=0,
            sticky="w",
            padx=15,
            pady=5
        )
        self.metode = tk.StringVar(value="QRIS")
        frame_bayar = tk.Frame(root)
        frame_bayar.grid(
            row=8,
            column=1,
            sticky="w",
            padx=10
        )
        tk.Radiobutton(
            master=frame_bayar,
            text="QRIS",
            variable=self.metode,
            value="QRIS"
        ).pack(side="left")
        tk.Radiobutton(
            master=frame_bayar,
            text="M-Banking",
            variable=self.metode,
            value="M-Banking"
        ).pack(side="left")
        tk.Radiobutton(
            master=frame_bayar,
            text="Minimarket",
            variable=self.metode,
            value="Minimarket"
        ).pack(side="left")

        # Tombol Aksi Utama
        frame_tombol = tk.Frame(root)
        frame_tombol.grid(
            row=9,
            column=0,
            columnspan=2,
            pady=12
        )
        tk.Button(
            master=frame_tombol,
            text="Info Event & Stok",
            command=self.aksi_info_event
        ).pack(side="left", padx=5)
        tk.Button(
            master=frame_tombol,
            text="Pesan & Bayar",
            command=self.aksi_pesan_tiket
        ).pack(side="left", padx=5)
        tk.Button(
            master= frame_tombol,
            text="Lihat Riwayat",
            command=self.aksi_lihat_riwayat
        ).pack(side="left", padx=5)

        # Label Status Ringkas di GUI
        self.label_hasil = tk.Label(
            master=root,
            text="Detail E-Ticket & Kode Booking akan tampil setelah pesan.",
            font=("Arial", 9)
        )
        self.label_hasil.grid(
            row=10,
            column=0,
            columnspan=2,
            pady=5
        )

        # Tombol Keluar GUI untuk Kembali ke Pemilihan Role
        tk.Button(
            master=root,
            text="Keluar / Ganti Role",
            command=self.keluar_gui,
            width=22
        ).grid(
            row=11,
            column=0,
            columnspan=2,
            pady=8
        )

    def keluar_gui(self) -> None:
        self.root.destroy()

    def _ambil_tiket_terpilih(self) -> Union[TiketReguler, TiketVIP]:
        key = f"{self.event_pilihan.get()} - {self.kategori.get()}"
        return self.daftar_tiket[key]

    def aksi_info_event(self) -> None:
        pembeli = Pembeli("Pengunjung", "081200000000")
        pembeli.lihatInfoEvent(self.daftar_tiket, self.daftar_merch)
        self.label_hasil.config(text="Info event & stok merchandise telah dicetak ke terminal.")

    def aksi_pesan_tiket(self) -> None:
        nama = self.entry_nama.get().strip()
        no_hp = self.entry_hp.get().strip()
        jumlah_teks = self.entry_jumlah.get().strip()

        # Validasi Input Kosong
        if nama == "":
            messagebox.showerror("Error", "Nama Pembeli tidak boleh kosong!")
            return
        if no_hp == "":
            messagebox.showerror("Error", "No. HP tidak boleh kosong!")
            return
        if not no_hp.isdigit():
            messagebox.showerror("Error", "No. HP harus berupa angka!")
            return
        if jumlah_teks == "":
            messagebox.showerror("Error", "Jumlah tiket tidak boleh kosong!")
            return

        # Validasi Input Angka dengan try-except
        try:
            jumlah = int(jumlah_teks)
        except ValueError:
            messagebox.showerror("Error", "Jumlah tiket harus berupa angka!")
            return

        if jumlah <= 0:
            messagebox.showerror("Error", "Jumlah tiket harus lebih besar dari 0!")
            return

        tiket_dipilih = self._ambil_tiket_terpilih()

        # Validasi dan Hitung Merchandise (Checkbox + Qty)
        pesanan_merch = {}
        biaya_merch = 0

        if self.merch_kaos.get() == 1:
            qty_kaos_teks = self.entry_qty_kaos.get().strip()
            if qty_kaos_teks == "":
                messagebox.showerror("Error", "Jumlah Kaos Konser tidak boleh kosong!")
                return
            try:
                qty_kaos = int(qty_kaos_teks)
            except ValueError:
                messagebox.showerror("Error", "Jumlah Kaos Konser harus berupa angka!")
                return
            if qty_kaos <= 0:
                messagebox.showerror("Error", "Jumlah Kaos Konser harus lebih besar dari 0!")
                return
            pesanan_merch["Kaos Konser"] = qty_kaos
            biaya_merch += self.daftar_merch["Kaos Konser"]["harga"] * qty_kaos

        if self.merch_lanyard.get() == 1:
            qty_lanyard_teks = self.entry_qty_lanyard.get().strip()
            if qty_lanyard_teks == "":
                messagebox.showerror("Error", "Jumlah Lanyard & Stiker tidak boleh kosong!")
                return
            try:
                qty_lanyard = int(qty_lanyard_teks)
            except ValueError:
                messagebox.showerror("Error", "Jumlah Lanyard & Stiker harus berupa angka!")
                return
            if qty_lanyard <= 0:
                messagebox.showerror("Error", "Jumlah Lanyard & Stiker harus lebih besar dari 0!")
                return
            pesanan_merch["Lanyard & Stiker"] = qty_lanyard
            biaya_merch += self.daftar_merch["Lanyard & Stiker"]["harga"] * qty_lanyard

        # Cek Input Kode Promo (Jika kosong = tanpa promo)
        kode_promo = self.entry_promo.get().strip().upper()
        daftar_promo = {
            "HEMAT30": 30000,
            "KONSER50": 50000,
        }
        diskon_promo = None
        if kode_promo != "":
            if kode_promo in daftar_promo:
                diskon_promo = daftar_promo[kode_promo]
            else:
                messagebox.showerror(
                    "Error",
                    f"Kode promo '{kode_promo}' tidak valid! Kosongkan jika tidak memakai promo.",
                )
                return

        metode_bayar = self.metode.get()

        try:
            pembeli = Pembeli(nama, no_hp)
            pembeli.pesanTiket()
            pembeli.bayar(metode_bayar)

            # Generate kode booking acak untuk cetak tiket di lokasi
            kode_booking = generate_kode_booking()
            order = OrderTiket(
                kode_booking=kode_booking,
                pembeli=pembeli,
                tiket=tiket_dipilih,
                jumlah_tiket=jumlah,
                metode_pembayaran=metode_bayar
            )

            # Pemanggilan method Overloading pada class OrderTiket
            if biaya_merch > 0 and diskon_promo is not None:
                total = order.hitung_total_bayar(biaya_merch=biaya_merch, diskon_promo=diskon_promo)
            elif biaya_merch > 0:
                total = order.hitung_total_bayar(biaya_merch=biaya_merch)
            elif diskon_promo is not None:
                total = order.hitung_total_bayar(diskon_promo=diskon_promo)
            else:
                total = order.hitung_total_bayar()

            order.cetak_etiket(self.daftar_merch, pesanan_merch)
            self.riwayat_order.append(order)

            self.label_hasil.config(
                text=f"Berhasil! Kode Booking: {kode_booking} | Total: Rp{int(total):,}"
            )
            messagebox.showinfo(
                "Sukses",
                f"Pemesanan berhasil!\n\nKode Booking Anda: {kode_booking}\n"
                "Simpan kode ini untuk mencetak tiket di lokasi acara.",
            )
        except ValueError as err:
            messagebox.showerror("Error", str(err))

    def aksi_lihat_riwayat(self) -> None:
        nama = self.entry_nama.get().strip()
        if nama == "":
            messagebox.showerror("Error", "Nama Pembeli tidak boleh kosong untuk cek riwayat!")
            return
        pembeli = Pembeli(nama, "081200000000")
        pembeli.lihatRiwayat(self.riwayat_order)
        self.label_hasil.config(
            text=f"Riwayat & Kode Booking atas nama {nama} dicetak ke terminal."
        )


# ---------------------------------------------------------------------
# CLASS GUI 2: KHUSUS ADMIN / PENGELOLA TIKET
# ---------------------------------------------------------------------
class GuiPengelola:
    def __init__(
        self,
        root: tk.Tk,
        admin: AdminPengelola,
        daftar_tiket: Dict[str, Union[TiketReguler, TiketVIP]],
        daftar_merch: Dict[str, Dict[str, int]],
        riwayat_order: List[OrderTiket]
    ) -> None:
        self.root = root
        self.admin = admin
        self.daftar_tiket = daftar_tiket
        self.daftar_merch = daftar_merch
        self.riwayat_order = riwayat_order

        self.root.title("Aplikasi Pengelola Tiket - Admin Event")
        self.root.geometry("450x450")

        tk.Label(
            master=root,
            text="PANEL ADMIN PENGELOLA TIKET & MERCH",
            font=("Arial", 12, "bold")
        ).grid(
            row=0,
            column=0,
            columnspan=3,
            pady=(12, 10)
        )

        # --- Kelola Tiket Event ---
        tk.Label(master=root, text="Pilih Event:").grid(
            row=1,
            column=0,
            sticky="nw",
            padx=(18, 5),
            pady=5
        )
        self.event_pilihan = tk.StringVar(value="Soundfest Yogyakarta 2026")
        frame_event = tk.Frame(master=root)
        frame_event.grid(
            row=1,
            column=1,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=5
        )
        tk.Radiobutton(
            frame_event,
            text="Soundfest Yogyakarta 2026",
            variable=self.event_pilihan,
            value="Soundfest Yogyakarta 2026"
        ).pack(anchor="w")
        tk.Radiobutton(
            frame_event,
            text="Jogja Indie Night 2026",
            variable=self.event_pilihan,
            value="Jogja Indie Night 2026"
        ).pack(anchor="w")

        tk.Label(master=root, text="Kategori Tiket:").grid(
            row=2,
            column=0,
            sticky="w",
            padx=(18, 5),
            pady=5
        )
        self.kategori = tk.StringVar(value="REG")
        frame_kat = tk.Frame(master=root)
        frame_kat.grid(
            row=2,
            column=1,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=5
        )
        tk.Radiobutton(
            frame_kat,
            text="Tiket Reguler",
            variable=self.kategori,
            value="REG"
        ).pack(side="left")
        tk.Radiobutton(
            frame_kat,
            text="Tiket VIP",
            variable=self.kategori,
            value="VIP"
        ).pack(side="left", padx=10)

        tk.Label(master=root, text="Tambah Kuota:").grid(
            row=3,
            column=0,
            sticky="w",
            padx=(18, 5),
            pady=5
        )
        self.entry_kuota = tk.Entry(master=root, width=18)
        self.entry_kuota.grid(
            row=3,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )
        tk.Button(
            master=root,
            text="Update Kuota",
            command=self.aksi_tambah_kuota,
            width=15
        ).grid(
            row=3,
            column=2,
            padx=(5, 18),
            pady=5
        )

        tk.Label(master=root, text="Harga Dasar Baru:").grid(
            row=4,
            column=0,
            sticky="w",
            padx=(18, 5),
            pady=5
        )
        self.entry_harga = tk.Entry(master=root, width=18)
        self.entry_harga.grid(
            row=4,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )
        tk.Button(
            master=root,
            text="Ubah Harga",
            command=self.aksi_ubah_harga,
            width=15
        ).grid(
            row=4,
            column=2,
            padx=(5, 18),
            pady=5
        )

        # --- Kelola Stok Merchandise ---
        tk.Label(master=root, text="Item Merchandise:").grid(
            row=5,
            column=0,
            sticky="w",
            padx=(18, 5),
            pady=(12, 5)
        )
        self.merch_pilihan = tk.StringVar(value="Kaos Konser")
        frame_merch = tk.Frame(master=root)
        frame_merch.grid(
            row=5,
            column=1,
            columnspan=2,
            sticky="w",
            padx=5,
            pady=(12, 5)
        )
        tk.Radiobutton(
            frame_merch,
            text="Kaos Konser",
            variable=self.merch_pilihan,
            value="Kaos Konser"
        ).pack(side="left")
        tk.Radiobutton(
            frame_merch,
            text="Lanyard & Stiker",
            variable=self.merch_pilihan,
            value="Lanyard & Stiker"
        ).pack(side="left", padx=10)

        tk.Label(master=root, text="Tambah Stok:").grid(
            row=6,
            column=0,
            sticky="w",
            padx=(18, 5),
            pady=5
        )
        self.entry_stok_merch = tk.Entry(master=root, width=18)
        self.entry_stok_merch.grid(
            row=6,
            column=1,
            sticky="w",
            padx=5,
            pady=5
        )
        tk.Button(
            master=root,
            text="Update Stok",
            command=self.aksi_tambah_stok_merch,
            width=15
        ).grid(
            row=6,
            column=2,
            padx=(5, 18),
            pady=5
        )

        # --- Tombol Info, Laporan & Navigasi ---
        frame_bawah = tk.Frame(master=root)
        frame_bawah.grid(
            row=7,
            column=0,
            columnspan=3,
            pady=(16, 6)
        )
        tk.Button(
            frame_bawah,
            text="Cek Info & Stok",
            command=self.aksi_cek_info,
            width=18
        ).pack(side="left", padx=6)
        tk.Button(
            frame_bawah,
            text="Laporan Transaksi",
            command=self.aksi_laporan,
            width=18
        ).pack(side="left", padx=6)

        self.label_status = tk.Label(
            master=root,
            text="Output data & laporan dicetak ke terminal.",
            font=("Arial", 9)
        )
        self.label_status.grid(
            row=8,
            column=0,
            columnspan=3,
            pady=5
        )

        tk.Button(
            master=root,
            text="Keluar / Ganti Role",
            command=self.keluar_gui,
            width=22
        ).grid(
            row=9,
            column=0,
            columnspan=3,
            pady=8
        )

    def keluar_gui(self) -> None:
        self.root.destroy()

    def _ambil_tiket_terpilih(self) -> Union[TiketReguler, TiketVIP]:
        key = f"{self.event_pilihan.get()} - {self.kategori.get()}"
        return self.daftar_tiket[key]

    def aksi_tambah_kuota(self) -> None:
        kuota_teks = self.entry_kuota.get().strip()
        if kuota_teks == "":
            messagebox.showerror("Error", "Tambahan kuota tidak boleh kosong!")
            return
        try:
            tambahan = int(kuota_teks)
            tiket_dipilih = self._ambil_tiket_terpilih()
            self.admin.kelolaKuota(tiket_dipilih, tambahan)
            self.entry_kuota.delete(0, tk.END)
            self.label_status.config(text=f"Kuota tiket berhasil ditambah (+{tambahan}).")
            messagebox.showinfo("Sukses", "Kuota tiket berhasil diperbarui!")
        except ValueError as err:
            messagebox.showerror("Error", f"Input kuota tidak valid: {err}")

    def aksi_ubah_harga(self) -> None:
        harga_teks = self.entry_harga.get().strip()
        if harga_teks == "":
            messagebox.showerror("Error", "Harga dasar baru tidak boleh kosong!")
            return
        try:
            harga_baru = float(harga_teks)
            tiket_dipilih = self._ambil_tiket_terpilih()
            self.admin.ubahHargaTiket(tiket_dipilih, harga_baru)
            self.entry_harga.delete(0, tk.END)
            self.label_status.config(text=f"Harga dasar baru: Rp{int(harga_baru):,}")
            messagebox.showinfo("Sukses", "Harga dasar tiket berhasil diubah!")
        except ValueError as err:
            messagebox.showerror("Error", f"Input harga tidak valid: {err}")

    def aksi_tambah_stok_merch(self) -> None:
        stok_teks = self.entry_stok_merch.get().strip()
        if stok_teks == "":
            messagebox.showerror("Error", "Tambahan stok tidak boleh kosong!")
            return
        try:
            tambahan = int(stok_teks)
            item_dipilih = self.merch_pilihan.get()
            self.admin.kelolaStokMerch(
                self.daftar_merch,
                item_dipilih,
                tambahan
            )
            self.entry_stok_merch.delete(0, tk.END)
            self.label_status.config(text=f"Stok {item_dipilih} berhasil ditambah (+{tambahan}).")
            messagebox.showinfo("Sukses", f"Stok {item_dipilih} berhasil diperbarui!")
        except ValueError as err:
            messagebox.showerror("Error", f"Input stok tidak valid: {err}")

    def aksi_cek_info(self) -> None:
        Pembeli("Admin", "081200000000").lihatInfoEvent(self.daftar_tiket, self.daftar_merch)
        self.label_status.config(text="Info tiket & stok merchandise dicetak ke terminal.")

    def aksi_laporan(self) -> None:
        self.admin.lihatLaporanTransaksi(self.riwayat_order)
        self.label_status.config(text="Laporan transaksi dicetak ke terminal.")


# ---------------------------------------------------------------------
# MENU PEMILIHAN PERAN DI TERMINAL SEBELUM MEMBUKA GUI (IF - ELIF - ELSE)
# ---------------------------------------------------------------------
if __name__ == "__main__":
    admin_utama = AdminPengelola("ADM-01", "Pengelola Konser")
    daftar_tiket_event = {
        "Soundfest Yogyakarta 2026 - REG": TiketReguler(
            "Soundfest Yogyakarta 2026",
            250000,
            50,
            "Gate Umum A"
        ),
        "Soundfest Yogyakarta 2026 - VIP": TiketVIP(
            "Soundfest Yogyakarta 2026",
            250000,
            20,
            "VIP-A1",
            150000
        ),
        "Jogja Indie Night 2026 - REG": TiketReguler(
            "Jogja Indie Night 2026",
            180000,
            60,
            "Gate Selatan B"
        ),
        "Jogja Indie Night 2026 - VIP": TiketVIP(
            "Jogja Indie Night 2026",
            180000,
            15,
            "VIP-B1",
            120000
        ),
    }
    daftar_merchandise = {
        "Kaos Konser": {"harga": 75000, "stok": 30},
        "Lanyard & Stiker": {"harga": 25000, "stok": 50},
    }
    daftar_riwayat_order = []

    while True:
        print("\n==========================================")
        print("  SISTEM RESERVASI TIKET KONSER & EVENT   ")
        print("==========================================")
        print("Pilih Role Masuk Aplikasi:")
        print("1. Pembeli")
        print("2. Pengelola Tiket (Admin)")
        print("3. Keluar Program")

        pilihan_role = input("Masukkan pilihan (1/2/3): ").strip()

        if pilihan_role == "1":
            print("Membuka antarmuka Pembeli...")
            root = tk.Tk()
            app = GuiPembeli(
                root,
                daftar_tiket_event,
                daftar_merchandise,
                daftar_riwayat_order
            )
            root.mainloop()
        elif pilihan_role == "2":
            print("Membuka antarmuka Pengelola Tiket...")
            root = tk.Tk()
            app = GuiPengelola(
                root,
                admin_utama,
                daftar_tiket_event,
                daftar_merchandise,
                daftar_riwayat_order
            )
            root.mainloop()
        elif pilihan_role == "3":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid! Silakan masukkan 1, 2, atau 3.")