# =====================================================================
# FILE: main_gui.py
# Antarmuka Grafis (Tkinter GUI) - Sistem Reservasi Tiket Konser & Event
# =====================================================================

import tkinter as tk
from tkinter import messagebox
from model import TiketReguler, TiketVIP, Pembeli, OrderTiket, AdminPengelola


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
        self.root.geometry("450x490")

        tk.Label(root, text="FORM PEMESANAN TIKET EVENT", font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=10
        )

        # Input Data Pembeli
        tk.Label(root, text="Nama Pembeli:").grid(row=1, column=0, sticky="w", padx=15, pady=5)
        self.entry_nama = tk.Entry(root, width=28)
        self.entry_nama.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(root, text="No. HP:").grid(row=2, column=0, sticky="w", padx=15, pady=5)
        self.entry_hp = tk.Entry(root, width=28)
        self.entry_hp.grid(row=2, column=1, padx=10, pady=5)

        # Pilih Event Konser
        tk.Label(root, text="Event Konser:").grid(row=3, column=0, sticky="w", padx=15, pady=5)
        self.event_pilihan = tk.StringVar(value="Soundfest Yogyakarta 2026")
        tk.Radiobutton(
            root,
            text="Soundfest Yogyakarta 2026",
            variable=self.event_pilihan,
            value="Soundfest Yogyakarta 2026",
        ).grid(row=3, column=1, sticky="w", padx=10)

        tk.Label(root, text="Jumlah Tiket:").grid(row=4, column=0, sticky="w", padx=15, pady=5)
        self.entry_jumlah = tk.Entry(root, width=28)
        self.entry_jumlah.grid(row=4, column=1, padx=10, pady=5)

        # Kategori Tiket (Radiobutton)
        tk.Label(root, text="Kategori Tiket:").grid(row=5, column=0, sticky="w", padx=15, pady=5)
        self.kategori = tk.StringVar(value="REG")
        frame_kat = tk.Frame(root)
        frame_kat.grid(row=5, column=1, sticky="w", padx=10)
        tk.Radiobutton(frame_kat, text="Tiket Reguler", variable=self.kategori, value="REG").pack(anchor="w")
        tk.Radiobutton(frame_kat, text="Tiket VIP", variable=self.kategori, value="VIP").pack(anchor="w")

        # Opsi Tambahan (Checkbutton)
        tk.Label(root, text="Opsi Tambahan:").grid(row=6, column=0, sticky="w", padx=15, pady=5)
        self.pakai_merch = tk.IntVar()
        self.pakai_promo = tk.IntVar()
        frame_opsi = tk.Frame(root)
        frame_opsi.grid(row=6, column=1, sticky="w", padx=10)
        tk.Checkbutton(frame_opsi, text="Paket Merchandise (+Rp75.000)", variable=self.pakai_merch).pack(anchor="w")
        tk.Checkbutton(frame_opsi, text="Kode Promo (-Rp30.000)", variable=self.pakai_promo).pack(anchor="w")

        # Metode Pembayaran (Radiobutton)
        tk.Label(root, text="Metode Bayar:").grid(row=7, column=0, sticky="w", padx=15, pady=5)
        self.metode = tk.StringVar(value="QRIS")
        frame_bayar = tk.Frame(root)
        frame_bayar.grid(row=7, column=1, sticky="w", padx=10)
        tk.Radiobutton(frame_bayar, text="QRIS", variable=self.metode, value="QRIS").pack(side="left")
        tk.Radiobutton(frame_bayar, text="M-Banking", variable=self.metode, value="M-Banking").pack(side="left")
        tk.Radiobutton(frame_bayar, text="Minimarket", variable=self.metode, value="Minimarket").pack(side="left")

        # Tombol Aksi Utama
        frame_tombol = tk.Frame(root)
        frame_tombol.grid(row=8, column=0, columnspan=2, pady=12)
        tk.Button(frame_tombol, text="Info Event", command=self.aksi_info_event).pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Pesan & Bayar", command=self.aksi_pesan_tiket).pack(side="left", padx=5)
        tk.Button(frame_tombol, text="Lihat Riwayat", command=self.aksi_lihat_riwayat).pack(side="left", padx=5)

        # Label Status Ringkas di GUI (Detail dicetak ke Terminal)
        self.label_hasil = tk.Label(root, text="Detail E-Ticket & Info akan tampil di terminal.", font=("Arial", 9))
        self.label_hasil.grid(row=9, column=0, columnspan=2, pady=5)

        # Tombol Keluar GUI untuk Kembali ke Pemilihan Role
        tk.Button(root, text="Keluar / Ganti Role", command=self.keluar_gui, width=22).grid(
            row=10, column=0, columnspan=2, pady=8
        )

    def keluar_gui(self):
        self.root.destroy()

    def aksi_info_event(self):
        pembeli = Pembeli("Pengunjung", "0")
        pembeli.lihatInfoEvent(self.daftar_tiket)
        self.label_hasil.config(text="Info event telah dicetak ke terminal.")

    def aksi_pesan_tiket(self):
        nama = self.entry_nama.get().strip()
        no_hp = self.entry_hp.get().strip()

        if nama == "" or no_hp == "":
            messagebox.showerror("Error", "Nama dan No. HP tidak boleh kosong!")
            return

        # Validasi No. HP Wajib Angka
        try:
            int(no_hp)
            if not no_hp.isdigit():
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "No. HP harus berupa angka!")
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

        tiket_dipilih = self.daftar_tiket[self.kategori.get()]
        metode_bayar = self.metode.get()

        try:
            pembeli = Pembeli(nama, no_hp)
            pembeli.pesanTiket()
            pembeli.bayar(metode_bayar)

            kode_booking = f"TIX-{self.nomor_urut:03d}"
            order = OrderTiket(kode_booking, pembeli, tiket_dipilih, jumlah, metode_bayar)

            # Pemanggilan method Overloading pada class OrderTiket dengan variasi argumen
            if self.pakai_merch.get() == 1 and self.pakai_promo.get() == 1:
                total = order.hitung_total_bayar(75000, 30000)
            elif self.pakai_merch.get() == 1:
                total = order.hitung_total_bayar(75000)
            elif self.pakai_promo.get() == 1:
                total = order.hitung_total_bayar(diskon_promo=30000)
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
        pembeli = Pembeli(nama, "0")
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
        self.root.geometry("420x380")

        tk.Label(root, text="PANEL ADMIN PENGELOLA TIKET", font=("Arial", 12, "bold")).grid(
            row=0, column=0, columnspan=2, pady=10
        )

        # Pilih Kategori Tiket yang Dikelola
        tk.Label(root, text="Pilih Kategori:").grid(row=1, column=0, sticky="w", padx=15, pady=5)
        self.kategori = tk.StringVar(value="REG")
        frame_kat = tk.Frame(root)
        frame_kat.grid(row=1, column=1, sticky="w", padx=10)
        tk.Radiobutton(frame_kat, text="Tiket Reguler", variable=self.kategori, value="REG").pack(side="left")
        tk.Radiobutton(frame_kat, text="Tiket VIP", variable=self.kategori, value="VIP").pack(side="left")

        # Kelola Kuota Tiket
        tk.Label(root, text="Tambah Kuota:").grid(row=2, column=0, sticky="w", padx=15, pady=5)
        self.entry_kuota = tk.Entry(root, width=25)
        self.entry_kuota.grid(row=2, column=1, padx=10, pady=5)

        tk.Button(root, text="Update Kuota", command=self.aksi_tambah_kuota, width=20).grid(
            row=3, column=0, columnspan=2, pady=5
        )

        # Ubah Harga Dasar Tiket
        tk.Label(root, text="Harga Dasar Baru:").grid(row=4, column=0, sticky="w", padx=15, pady=5)
        self.entry_harga = tk.Entry(root, width=25)
        self.entry_harga.grid(row=4, column=1, padx=10, pady=5)

        tk.Button(root, text="Ubah Harga Dasar", command=self.aksi_ubah_harga, width=20).grid(
            row=5, column=0, columnspan=2, pady=5
        )

        # Tombol Cek Info & Laporan ke Terminal
        frame_laporan = tk.Frame(root)
        frame_laporan.grid(row=6, column=0, columnspan=2, pady=10)
        tk.Button(frame_laporan, text="Cek Kuota & Harga", command=self.aksi_cek_info).pack(side="left", padx=5)
        tk.Button(frame_laporan, text="Laporan Transaksi", command=self.aksi_laporan).pack(side="left", padx=5)

        self.label_status = tk.Label(root, text="Output data & laporan dicetak ke terminal.", font=("Arial", 9))
        self.label_status.grid(row=7, column=0, columnspan=2, pady=5)

        # Tombol Keluar GUI untuk Kembali ke Pemilihan Role
        tk.Button(root, text="Keluar / Ganti Role", command=self.keluar_gui, width=22).grid(
            row=8, column=0, columnspan=2, pady=8
        )

    def keluar_gui(self):
        self.root.destroy()

    def aksi_tambah_kuota(self):
        try:
            tambahan = int(self.entry_kuota.get())
            tiket_dipilih = self.daftar_tiket[self.kategori.get()]
            self.admin.kelolaKuota(tiket_dipilih, tambahan)
            self.label_status.config(text=f"Kuota berhasil ditambah (+{tambahan}).")
            messagebox.showinfo("Sukses", "Kuota tiket berhasil diperbarui!")
        except ValueError as err:
            messagebox.showerror("Error", f"Input kuota tidak valid: {err}")

    def aksi_ubah_harga(self):
        try:
            harga_baru = float(self.entry_harga.get())
            tiket_dipilih = self.daftar_tiket[self.kategori.get()]
            self.admin.ubahHargaTiket(tiket_dipilih, harga_baru)
            self.label_status.config(text=f"Harga dasar baru: Rp{int(harga_baru):,}")
            messagebox.showinfo("Sukses", "Harga dasar tiket berhasil diubah!")
        except ValueError as err:
            messagebox.showerror("Error", f"Input harga tidak valid: {err}")

    def aksi_cek_info(self):
        Pembeli("Admin", "0").lihatInfoEvent(self.daftar_tiket)
        self.label_status.config(text="Info kuota & harga dicetak ke terminal.")

    def aksi_laporan(self):
        self.admin.lihatLaporanTransaksi(self.riwayat_order)
        self.label_status.config(text="Laporan transaksi dicetak ke terminal.")


# ---------------------------------------------------------------------
# MENU PEMILIHAN PERAN DI TERMINAL SEBELUM MEMBUKA GUI (IF - ELIF - ELSE)
# ---------------------------------------------------------------------
if __name__ == "__main__":
    # Inisialisasi data objek bersama agar tersimpan saat berganti role
    admin_utama = AdminPengelola("ADM-01", "Pengelola Konser")
    daftar_tiket_event = {
        "REG": TiketReguler("Soundfest Yogyakarta 2026", 250000, 50, "Gate Umum A"),
        "VIP": TiketVIP("Soundfest Yogyakarta 2026", 250000, 20, "VIP-A1", 150000),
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