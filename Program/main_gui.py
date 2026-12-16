# =====================================================================
# FILE: main_gui.py
# Antarmuka Grafis (Tkinter GUI) - Sistem Reservasi Tiket Konser & Event
# =====================================================================

import tkinter as tk
from tkinter import messagebox
from model import TiketReguler, TiketVIP, Pembeli, OrderTiket, AdminPengelola, validasi_no_hp


# ---------------------------------------------------------------------
# CLASS GUI 1: KHUSUS PEMBELI
# ---------------------------------------------------------------------
class GuiPembeli:
    def __init__(self, root, daftar_tiket, riwayat_order):
        self.root = root
        self.daftar_tiket = daftar_tiket
        self.riwayat_order = riwayat_order
        self.nomor_urut = len(riwayat_order) + 1

        self.root.title("Aplikasi Pembeli - Reservasi Tiket Konser & Event")
        self.root.geometry("470x540")

        tk.Label(root, text="FORM PEMESANAN TIKET EVENT", font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=10
        )

        # Input Data Pembeli
        tk.Label(root, text="Nama Pembeli:").grid(row=1, column=0, sticky="w", padx=15, pady=5)
        self.entry_nama = tk.Entry(root, width=30)
        self.entry_nama.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(root, text="No. HP:").grid(row=2, column=0, sticky="w", padx=15, pady=5)
        self.entry_hp = tk.Entry(root, width=30)
        self.entry_hp.grid(row=2, column=1, padx=10, pady=5)

        # Pilih Event Konser (> 1 Event)
        tk.Label(root, text="Pilih Event:").grid(row=3, column=0, sticky="w", padx=15, pady=5)
        self.event_pilihan = tk.StringVar(value="Soundfest Yogyakarta 2026")
        frame_event = tk.Frame(root)
        frame_event.grid(row=3, column=1, sticky="w", padx=10)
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

        tk.Label(root, text="Jumlah Tiket:").grid(row=4, column=0, sticky="w", padx=15, pady=5)
        self.entry_jumlah = tk.Entry(root, width=30)
        self.entry_jumlah.grid(row=4, column=1, padx=10, pady=5)

        # Kategori Tiket (Radiobutton)
        tk.Label(root, text="Kategori Tiket:").grid(row=5, column=0, sticky="w", padx=15, pady=5)
        self.kategori = tk.StringVar(value="REG")
        frame_kat = tk.Frame(root)
        frame_kat.grid(row=5, column=1, sticky="w", padx=10)
        tk.Radiobutton(frame_kat, text="Tiket Reguler", variable=self.kategori, value="REG").pack(anchor="w")
        tk.Radiobutton(frame_kat, text="Tiket VIP", variable=self.kategori, value="VIP").pack(anchor="w")

        # Pemilihan Merchandise (Checkbutton)
        tk.Label(root, text="Merchandise:").grid(row=6, column=0, sticky="w", padx=15, pady=5)
        self.merch_kaos = tk.IntVar()
        self.merch_lanyard = tk.IntVar()
        frame_merch = tk.Frame(root)
        frame_merch.grid(row=6, column=1, sticky="w", padx=10)
        tk.Checkbutton(frame_merch, text="Kaos Konser (+Rp75.000)", variable=self.merch_kaos).pack(anchor="w")
        tk.Checkbutton(frame_merch, text="Lanyard & Stiker (+Rp25.000)", variable=self.merch_lanyard).pack(anchor="w")

        # Input Kode Promo dengan Nilai Default (Bisa Dihapus Jika Tidak Pakai)
        tk.Label(root, text="Kode Promo:").grid(row=7, column=0, sticky="w", padx=15, pady=5)
        self.entry_promo = tk.Entry(root, width=30)
        self.entry_promo.insert(0, "HEMAT30")
        self.entry_promo.grid(row=7, column=1, padx=10, pady=5)

        # Metode Pembayaran (Radiobutton)
        tk.Label(root, text="Metode Bayar:").grid(row=8, column=0, sticky="w", padx=15, pady=5)
        self.metode = tk.StringVar(value="QRIS")
        frame_bayar = tk.Frame(root)
        frame_bayar.grid(row=8, column=1, sticky="w", padx=10)
        tk.Radiobutton(frame_bayar, text="QRIS", variable=self.metode, value="QRIS").pack(side="left")
        tk.Radiobutton(frame_bayar, text="M-Banking", variable=self.metode, value="M-Banking").pack(side="left")
        tk.Radiobutton(frame_bayar, text="Minimarket", variable=self.metode, value="Minimarket").pack(side="left")

        # Tombol Aksi Utama
        frame_tombol = tk.Frame(root)
        frame_tombol.grid(row=9, column=0, columnspan=2, pady=12)
        tk.Button(frame_tombol, text="Info Event", command=self.aksi_info_event).pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Pesan & Bayar", command=self.aksi_pesan_tiket).pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Lihat Riwayat", command=self.aksi_lihat_riwayat).pack(side="left", padx=5)

        # Label Status Ringkas di GUI (Detail dicetak ke Terminal)
        self.label_hasil = tk.Label(root, text="Detail E-Ticket & Info akan tampil di terminal.", font=("Arial", 9))
        self.label_hasil.grid(row=10, column=0, columnspan=2, pady=5)

        # Tombol Keluar GUI untuk Kembali ke Pemilihan Role
        tk.Button(root, text="Keluar / Ganti Role", command=self.keluar_gui, width=22).grid(
            row=11, column=0, columnspan=2, pady=8
        )

    def keluar_gui(self):
        self.root.destroy()

    def _ambil_tiket_terpilih(self):
        key = f"{self.event_pilihan.get()} - {self.kategori.get()}"
        if key in self.daftar_tiket:
            return self.daftar_tiket[key]
        # Fallback jika menggunakan dictionary key sederhana ("REG" / "VIP")
        return self.daftar_tiket[self.kategori.get()]

    def aksi_info_event(self):
        pembeli = Pembeli("Pengunjung", "081200000000")
        pembeli.lihatInfoEvent(self.daftar_tiket)
        self.label_hasil.config(text="Info event telah dicetak ke terminal.")

    def aksi_pesan_tiket(self):
        nama = self.entry_nama.get().strip()
        no_hp_raw = self.entry_hp.get().strip()

        if nama == "":
            messagebox.showerror("Error", "Nama Pembeli tidak boleh kosong!")
            return

        # Validasi No. HP Indonesia (10-13 digit, awalan 08 / +62 / 62)
        try:
            no_hp_valid = validasi_no_hp(no_hp_raw)
        except ValueError as err:
            messagebox.showerror("Error", str(err))
            return

        # Validasi Jumlah Tiket Wajib Angka
        try:
            jumlah = int(self.entry_jumlah.get())
        except ValueError:
            messagebox.showerror("Error", "Jumlah tiket harus berupa angka!")
            return

        if jumlah <= 0:
            messagebox.showerror("Error", "Jumlah tiket harus lebih besar dari 0!")
            return

        # Ambil Tiket (Tangani KeyError jika kategori/event tidak ditemukan)
        try:
            tiket_dipilih = self._ambil_tiket_terpilih()
        except KeyError:
            messagebox.showerror("Error", "Kategori atau event tiket tidak ditemukan!")
            return

        # Hitung Merchandise dari Checkbox
        biaya_merch = 0
        if self.merch_kaos.get() == 1:
            biaya_merch += 75000
        if self.merch_lanyard.get() == 1:
            biaya_merch += 25000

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
                messagebox.showerror("Error", f"Kode promo '{kode_promo}' tidak valid! Kosongkan jika tidak memakai promo.")
                return

        metode_bayar = self.metode.get()

        try:
            pembeli = Pembeli(nama, no_hp_valid)
            pembeli.pesanTiket()
            pembeli.bayar(metode_bayar)

            kode_booking = f"TIX-{self.nomor_urut:03d}"
            order = OrderTiket(kode_booking, pembeli, tiket_dipilih, jumlah, metode_bayar)

            # Pemanggilan method Overloading pada class OrderTiket
            if biaya_merch > 0 and diskon_promo is not None:
                total = order.hitung_total_bayar(biaya_merch, diskon_promo)
            elif biaya_merch > 0:
                total = order.hitung_total_bayar(biaya_merch)
            elif diskon_promo is not None:
                total = order.hitung_total_bayar(diskon_promo=diskon_promo)
            else:
                total = order.hitung_total_bayar()

            order.cetak_etiket()

            self.riwayat_order.append(order)
            self.nomor_urut += 1

            self.label_hasil.config(text=f"Berhasil! Total: Rp{int(total):,} (E-Ticket di terminal)")
            messagebox.showinfo("Sukses", f"Pemesanan berhasil!\nKode Booking: {kode_booking}")
        except ValueError as err:
            messagebox.showerror("Error", str(err))

    def aksi_lihat_riwayat(self):
        nama = self.entry_nama.get().strip()
        if nama == "":
            messagebox.showerror("Error", "Isi Nama Pembeli terlebih dahulu untuk cek riwayat!")
            return
        pembeli = Pembeli(nama, "081200000000")
        pembeli.lihatRiwayat(self.riwayat_order)
        self.label_hasil.config(text=f"Riwayat atas nama {nama} dicetak ke terminal.")


# ---------------------------------------------------------------------
# CLASS GUI 2: KHUSUS ADMIN / PENGELOLA TIKET
# ---------------------------------------------------------------------
class GuiPengelola:
    def __init__(self, root, admin, daftar_tiket, riwayat_order):
        self.root = root
        self.admin = admin
        self.daftar_tiket = daftar_tiket
        self.riwayat_order = riwayat_order

        self.root.title("Aplikasi Pengelola Tiket - Admin Event")
        self.root.geometry("450x420")

        tk.Label(root, text="PANEL ADMIN PENGELOLA TIKET", font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=10
        )

        # Pilih Event yang Dikelola (> 1 Event)
        tk.Label(root, text="Pilih Event:").grid(row=1, column=0, sticky="w", padx=15, pady=5)
        self.event_pilihan = tk.StringVar(value="Soundfest Yogyakarta 2026")
        frame_event = tk.Frame(root)
        frame_event.grid(row=1, column=1, sticky="w", padx=10)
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

        # Pilih Kategori Tiket yang Dikelola
        tk.Label(root, text="Pilih Kategori:").grid(row=2, column=0, sticky="w", padx=15, pady=5)
        self.kategori = tk.StringVar(value="REG")
        frame_kat = tk.Frame(root)
        frame_kat.grid(row=2, column=1, sticky="w", padx=10)
        tk.Radiobutton(frame_kat, text="Tiket Reguler", variable=self.kategori, value="REG").pack(side="left")
        tk.Radiobutton(frame_kat, text="Tiket VIP", variable=self.kategori, value="VIP").pack(side="left")

        # Kelola Kuota Tiket
        tk.Label(root, text="Tambah Kuota:").grid(row=3, column=0, sticky="w", padx=15, pady=5)
        self.entry_kuota = tk.Entry(root, width=25)
        self.entry_kuota.grid(row=3, column=1, padx=10, pady=5)

        tk.Button(root, text="Update Kuota", command=self.aksi_tambah_kuota, width=20).grid(
            row=4, column=0, columnspan=2, pady=5
        )

        # Ubah Harga Dasar Tiket
        tk.Label(root, text="Harga Dasar Baru:").grid(row=5, column=0, sticky="w", padx=15, pady=5)
        self.entry_harga = tk.Entry(root, width=25)
        self.entry_harga.grid(row=5, column=1, padx=10, pady=5)

        tk.Button(root, text="Ubah Harga Dasar", command=self.aksi_ubah_harga, width=20).grid(
            row=6, column=0, columnspan=2, pady=5
        )

        # Tombol Cek Info & Laporan ke Terminal
        frame_laporan = tk.Frame(root)
        frame_laporan.grid(row=7, column=0, columnspan=2, pady=10)
        tk.Button(frame_laporan, text="Cek Kuota & Harga", command=self.aksi_cek_info).pack(side="left", padx=5)
        tk.Button(frame_laporan, text="Laporan Transaksi", command=self.aksi_laporan).pack(side="left", padx=5)

        self.label_status = tk.Label(root, text="Output data & laporan dicetak ke terminal.", font=("Arial", 9))
        self.label_status.grid(row=8, column=0, columnspan=2, pady=5)

        # Tombol Keluar GUI untuk Kembali ke Pemilihan Role
        tk.Button(root, text="Keluar / Ganti Role", command=self.keluar_gui, width=22).grid(
            row=9, column=0, columnspan=2, pady=8
        )

    def keluar_gui(self):
        self.root.destroy()

    def _ambil_tiket_terpilih(self):
        key = f"{self.event_pilihan.get()} - {self.kategori.get()}"
        if key in self.daftar_tiket:
            return self.daftar_tiket[key]
        return self.daftar_tiket[self.kategori.get()]

    def aksi_tambah_kuota(self):
        try:
            tambahan = int(self.entry_kuota.get())
            tiket_dipilih = self._ambil_tiket_terpilih()
            self.admin.kelolaKuota(tiket_dipilih, tambahan)
            self.label_status.config(text=f"Kuota berhasil ditambah (+{tambahan}).")
            messagebox.showinfo("Sukses", "Kuota tiket berhasil diperbarui!")
        except KeyError:
            messagebox.showerror("Error", "Kategori atau event tiket tidak ditemukan!")
        except (ValueError, OverflowError) as err:
            messagebox.showerror("Error", f"Input kuota tidak valid: {err}")

    def aksi_ubah_harga(self):
        try:
            harga_baru = float(self.entry_harga.get())
            tiket_dipilih = self._ambil_tiket_terpilih()
            self.admin.ubahHargaTiket(tiket_dipilih, harga_baru)
            self.label_status.config(text=f"Harga dasar baru: Rp{int(harga_baru):,}")
            messagebox.showinfo("Sukses", "Harga dasar tiket berhasil diubah!")
        except KeyError:
            messagebox.showerror("Error", "Kategori atau event tiket tidak ditemukan!")
        except (ValueError, OverflowError) as err:
            messagebox.showerror("Error", f"Input harga tidak valid: {err}")

    def aksi_cek_info(self):
        Pembeli("Admin", "081200000000").lihatInfoEvent(self.daftar_tiket)
        self.label_status.config(text="Info kuota & harga dicetak ke terminal.")

    def aksi_laporan(self):
        self.admin.lihatLaporanTransaksi(self.riwayat_order)
        self.label_status.config(text="Laporan transaksi dicetak ke terminal.")


# ---------------------------------------------------------------------
# MENU PEMILIHAN PERAN DI TERMINAL SEBELUM MEMBUKA GUI (IF - ELIF - ELSE)
# ---------------------------------------------------------------------
if __name__ == "__main__":
    admin_utama = AdminPengelola("ADM-01", "Pengelola Konser")
    daftar_tiket_event = {
        "Soundfest Yogyakarta 2026 - REG": TiketReguler("Soundfest Yogyakarta 2026", 250000, 50, "Gate Umum A"),
        "Soundfest Yogyakarta 2026 - VIP": TiketVIP("Soundfest Yogyakarta 2026", 250000, 20, "VIP-A1", 150000),
        "Jogja Indie Night 2026 - REG": TiketReguler("Jogja Indie Night 2026", 180000, 60, "Gate Selatan B"),
        "Jogja Indie Night 2026 - VIP": TiketVIP("Jogja Indie Night 2026", 180000, 15, "VIP-B1", 120000),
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

        try:
            pilihan_role = input("Masukkan pilihan (1/2/3): ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nProgram dihentikan.")
            break

        if pilihan_role == "1":
            print("Membuka antarmuka Pembeli...")
            root = tk.Tk()
            app = GuiPembeli(root, daftar_tiket_event, daftar_riwayat_order)
            root.mainloop()
        elif pilihan_role == "2":
            print("Membuka antarmuka Pengelola Tiket...")
            root = tk.Tk()
            app = GuiPengelola(root, admin_utama, daftar_tiket_event, daftar_riwayat_order)
            root.mainloop()
        elif pilihan_role == "3":
            print("Program selesai. Terima kasih!")
            break
        else:
            print("Pilihan tidak valid! Silakan masukkan 1, 2, atau 3.")