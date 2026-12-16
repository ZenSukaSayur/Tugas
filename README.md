   # Product Requirements Document (PRD)

   ## Sistem Reservasi Tiket Konser & Event (Berbasis Python OOP & Tkinter GUI)

   ### 1. Informasi Umum Proyek

   * **Nama Produk:** Sistem Reservasi Tiket Konser & Event

   * **Target Pengguna (Actors):**
   1. **Pembeli:** Pengguna yang melihat jadwal event, memilih kategori tiket, menambahkan paket/promo, melakukan pembayaran, dan menerima E-Ticket.
   2. **Admin / Pengelola Tiket:** Pengelola acara yang mengatur data event, memperbarui kuota tiket, menyesuaikan harga dasar tiket, dan memantau laporan transaksi.

   * **Teknologi & Arsitektur:** Python 3.x, Pemrograman Berorientasi Objek (OOP), Antarmuka Grafis `Tkinter`

   * **Struktur Modul Kode:**
   * `model.py`: Menyimpan seluruh logika bisnis (*business logic*), enkapsulasi data, pewarisan (*inheritance*), polimorfisme (*overriding* & simulasi *overloading*), entitas `Pembeli`, entitas `AdminPengelola`, dan transaksi `OrderTiket`.
   * `main_gui.py`: Menyimpan kelas antarmuka grafis (`AplikasiTiketEvent`) menggunakan `Tkinter`, validasi *exception handling* (`try-except`), serta notifikasi `messagebox`.

   ### 2. Tujuan & Ruang Lingkup Sistem

   Aplikasi ini dirancang untuk mengelola reservasi tiket konser maupun festival secara terstruktur dengan pembagian hak akses antara **Pembeli** dan **Admin / Pengelola Tiket**. Ruang lingkup fungsionalitas sistem meliputi:

   1. **Manajemen Event & Tiket (Admin / Pengelola Tiket):** Menambah atau memperbarui kuota tiket (`tambah_kuota`), mengatur harga dasar tiket (`set_harga_dasar`), serta memantau laporan transaksi pemesanan.
   2. **Informasi Event (Pembeli):** Menampilkan daftar konser/event beserta sisa kuota dan tarif dasar tiket.
   3. **Pemesanan & Validasi (Pembeli):** Menerima input identitas pembeli serta jumlah tiket dengan validasi input dan pengecekan ketersediaan kuota.
   4. **Kategori Tiket Polimorfik (Pembeli):** Pilihan **Tiket Reguler** dan **Tiket VIP** berbasis pewarisan class dengan perhitungan tarif satuan berbeda.
   5. **Opsi Tambahan & Pembayaran (Pembeli):** Mendukung tambahan **Paket Merchandise**, **Kode Promo**, serta metode pembayaran (**QRIS**, **M-Banking**, atau **Minimarket**).
   6. **Pencetakan E-Ticket & Riwayat (Sistem & Pembeli):** Mencetak bukti transaksi (**E-Ticket**) secara otomatis, memperbarui sisa kuota tiket, dan menyimpan log riwayat transaksi.

   ### 3. Penjelasan Alur Sistem (*System Flow*)

   Alur kerja sistem dirancang selaras dengan **Use Case Diagram** dan **Activity Diagram** (pembagian kolom swimlane antara **Admin / Pengelola Tiket**, **Pembeli**, dan **Sistem**):

   #### A. Alur Pengelolaan Tiket (Admin / Pengelola Tiket)
   1. **Pengaturan Data Event & Tiket:** Admin / Pengelola Tiket membuka menu pengelolaan event untuk mengatur harga dasar tiket (`set_harga_dasar`) maupun menambah stok kuota tiket (`tambah_kuota`) sebelum atau selama periode penjualan berlangsung.
   2. **Pemantauan Laporan:** Admin dapat melihat rekapitulasi seluruh transaksi `OrderTiket` yang telah berhasil diproses oleh sistem.

   #### B. Alur Pemesanan Tiket (Pembeli & Sistem)
   1. **Inisialisasi & Informasi Event (Pembeli):** Pembeli membuka aplikasi dan melihat daftar event konser/festival yang tersedia beserta rincian kuota dan harga dasar.
   2. **Pengisian Data & Pemilihan Tiket (Pembeli):**
      * Pembeli mengisi nama lengkap, nomor HP, dan jumlah tiket yang ingin dibeli.
      * Pembeli memilih event yang dituju serta menentukan kategori tiket (**Reguler** atau **VIP**).
      * Pembeli dapat mencentang opsi tambahan (**Paket Merchandise**) dan/atau memasukkan **Kode Promo** (opsional).
      * Pembeli memilih salah satu metode pembayaran: **QRIS**, **M-Banking**, atau **Minimarket**.
   3. **Validasi Input & Ketersediaan Kuota (Sistem):**
      * Saat tombol pemesanan ditekan, sistem memeriksa kelengkapan data dan memastikan jumlah tiket berupa bilangan bulat positif (`> 0`).
      * Sistem memeriksa apakah jumlah tiket yang diminta tidak melebihi sisa `_kuota` pada objek tiket yang dipilih. Jika tidak valid, sistem menampilkan pop-up peringatan (`messagebox`).
   4. **Kalkulasi Polimorfik & Pemrosesan Transaksi (Sistem):**
      * Sistem menginstansiasi objek `Pembeli` dan `OrderTiket`.
      * Sistem memanggil method `hitung_harga_satuan()` sesuai kategori tiket yang dipilih (*Overriding*), lalu menghitung total tagihan akhir melalui `hitung_total_bayar()` dengan memperhitungkan biaya merchandise serta potongan promo (*Simulasi Overloading*).
   5. **Pengurangan Kuota, Pencetakan E-Ticket, & Riwayat (Sistem $\rightarrow$ Pembeli):**
      * Sistem memproses pembayaran, memanggil `kurangi_kuota()` untuk memperbarui stok tiket, mencetak rincian **E-Ticket** ke layar aplikasi, dan menyimpannya ke dalam daftar riwayat pemesanan.

   ### 4. Arsitektur Class & Relasi Antar-Class

   Berdasarkan **Class Diagram**, lapisan logika bisnis (`model.py`) terdiri dari **6 Class Utama** (`AdminPengelola`, `Pembeli`, `TiketEvent`, `TiketReguler`, `TiketVIP`, dan `OrderTiket`):

   #### 4.1 Relasi Antar-Class

   1. **Generalization / Inheritance (`--|`):**
      * `TiketReguler --|> TiketEvent` dan `TiketVIP --|> TiketEvent`.
      * Kedua subclass mewarisi atribut umum (`_nama_event`, `_kuota`, `__harga_dasar`) dan method manajemen kuota/harga dari superclass `TiketEvent` menggunakan `super().__init__()`, serta melakukan *overriding* pada method `hitung_harga_satuan()`.

   2. **Directed Association (`-->`) & Multiplicity:**
      * `AdminPengelola "1" --> "1..*" TiketEvent`: Satu admin/pengelola tiket mengelola satu atau banyak data tiket event (kuota dan harga dasar).
      * `AdminPengelola "1" --> "0..*" OrderTiket`: Admin dapat memantau nol atau banyak transaksi pemesanan tiket.
      * `Pembeli "1" --> "1..*" TiketEvent`: Satu pembeli dapat memilih satu atau lebih jenis tiket event.
      * `Pembeli "1" --> "1..*" OrderTiket`: Satu pembeli dapat melakukan satu atau lebih transaksi pemesanan tiket.
      * `OrderTiket "1" --> "1" TiketEvent`: Setiap satu transaksi pesanan terhubung secara spesifik dengan satu objek kategori tiket event yang dibeli.

   ### 5. Spesifikasi Detail Tiap Class (Atribut & Method)

   #### 5.1 Class `AdminPengelola` *(Entitas Pengelola Tiket)*
   Merepresentasikan pengelola konser/event yang bertanggung jawab mengatur kuota, harga dasar tiket, dan memantau laporan transaksi.

   | Komponen | Nama & Tipe / Parameter | Visibilitas | Deskripsi |
   | :--- | :--- | :---: | :--- |
   | **Atribut** | `_id_admin : String` | `#` Protected | Kode identitas unik admin/pengelola tiket. |
   | **Atribut** | `_nama_admin : String` | `#` Protected | Nama lengkap admin/pengelola tiket. |
   | **Method** | `kelolaKuota(tiket, tambahan_kuota) : void` | `+` Public | Menambah atau memperbarui stok `_kuota` pada objek `TiketEvent`. |
   | **Method** | `ubahHargaTiket(tiket, harga_baru) : void` | `+` Public | Memperbarui `__harga_dasar` pada objek `TiketEvent` melalui setter resmi. |
   | **Method** | `lihatLaporanTransaksi(daftar_order) : String` | `+` Public | Menampilkan rekapitulasi seluruh transaksi `OrderTiket` yang masuk. |

   #### 5.2 Class `Pembeli` *(Entitas Pelanggan)*
   Merepresentasikan pengguna yang berinteraksi dengan sistem untuk melakukan pemesanan dan pembayaran.

   | Komponen | Nama & Tipe / Parameter | Visibilitas | Deskripsi |
   | :--- | :--- | :---: | :--- |
   | **Atribut** | `_nama : String` | `#` Protected | Menyimpan nama lengkap pembeli. |
   | **Atribut** | `_no_hp : String` | `#` Protected | Menyimpan nomor telepon aktif pembeli untuk identitas E-Ticket. |
   | **Method** | `lihatInfoEvent() : String` | `+` Public | Menampilkan informasi daftar konser/event yang tersedia. |
   | **Method** | `pesanTiket() : Boolean` | `+` Public | Mengonfirmasi kesiapan data pembeli sebelum pesanan diproses. |
   | **Method** | `bayar() : Boolean` | `+` Public | Mengonfirmasi proses pembayaran yang dilakukan pembeli. |
   | **Method** | `lihatRiwayat() : String` | `+` Public | Mengembalikan ringkasan riwayat pemesanan milik pembeli. |

   #### 5.3 Class `TiketEvent` *(Superclass / Class Induk)*
   Menjadi kerangka dasar kategori tiket konser/event dan menjaga integritas data harga dasar serta kuota melalui prinsip *Encapsulation*.

   | Komponen | Nama & Tipe / Parameter | Visibilitas | Deskripsi |
   | :--- | :--- | :---: | :--- |
   | **Atribut** | `_nama_event : String` | `#` Protected | Nama konser atau festival yang diselenggarakan. |
   | **Atribut** | `_kuota : Integer` | `#` Protected | Jumlah sisa kursi/tiket yang masih tersedia. |
   | **Atribut** | `__harga_dasar : Float` | `-` Private | Harga dasar tiket sebelum pajak hiburan atau biaya fasilitas tambahan. |
   | **Method** | `get_harga_dasar() : Float` | `+` Public | *Getter* resmi untuk membaca nilai atribut private `__harga_dasar`. |
   | **Method** | `set_harga_dasar(harga_baru) : void` | `+` Public | *Setter* resmi untuk memperbarui `__harga_dasar` dengan validasi nilai harus `> 0`. |
   | **Method** | `tambah_kuota(jumlah) : void` | `+` Public | Menambahkan stok `_kuota` tiket oleh Admin/Pengelola. |
   | **Method** | `kurangi_kuota(jumlah) : void` | `+` Public | Memvalidasi ketersediaan stok dan mengurangi `_kuota` sejumlah tiket yang dipesan. |
   | **Method** | `hitung_harga_satuan() : Float` | `+` Public | Method dasar perhitungan harga per tiket (akan di-*override* oleh subclass). |

   #### 5.4 Class `TiketReguler` *(Subclass 1 — Mewarisi `TiketEvent`)*
   Spesialisasi kategori tiket standar (*general admission*) dengan akses masuk reguler.

   | Komponen | Nama & Tipe / Parameter | Visibilitas | Deskripsi |
   | :--- | :--- | :---: | :--- |
   | **Atribut** | `_gate_masuk : String` | `#` Protected | Nama pintu masuk khusus pemegang tiket reguler (misal: *"Gate Umum A"*). |
   | **Method** | `hitung_harga_satuan() : Float` | `+` Public | **Overriding:** Menghitung harga dasar ditambah pajak hiburan standar sebesar **10%**. |

   #### 5.5 Class `TiketVIP` *(Subclass 2 — Mewarisi `TiketEvent`)*
   Spesialisasi kategori tiket eksklusif dengan tempat duduk khusus dan fasilitas tambahan.

   | Komponen | Nama & Tipe / Parameter | Visibilitas | Deskripsi |
   | :--- | :--- | :---: | :--- |
   | **Atribut** | `_nomor_kursi : String` | `#` Protected | Nomor tempat duduk khusus penonton VIP (misal: *"VIP-01"*). |
   | **Atribut** | `_biaya_fasilitas : Float` | `#` Protected | Biaya tambahan untuk akses *VIP Lounge* dan *Soundcheck*. |
   | **Method** | `hitung_harga_satuan() : Float` | `+` Public | **Overriding:** Menghitung harga dasar + `_biaya_fasilitas` + pajak hiburan VIP sebesar **15%**. |

   #### 5.6 Class `OrderTiket` *(Class Transaksi)*
   Mengelola transaksi pemesanan tiket, menghitung total pembayaran beserta opsi tambahan/diskon, serta mencetak bukti E-Ticket.

   | Komponen | Nama & Tipe / Parameter | Visibilitas | Deskripsi |
   | :--- | :--- | :---: | :--- |
   | **Atribut** | `_kode_booking : String` | `#` Protected | Kode unik transaksi pemesanan (misal: `BKG-001`). |
   | **Atribut** | `_jumlah_tiket : Integer` | `#` Protected | Jumlah tiket yang dipesan dalam satu transaksi. |
   | **Atribut** | `_metode_pembayaran : String` | `#` Protected | Metode pembayaran yang dipilih (`QRIS`, `M-Banking`, atau `Minimarket`). |
   | **Atribut** | `_total_bayar : Float` | `#` Protected | Total nominal akhir yang wajib dibayarkan pembeli. |
   | **Method** | `hitung_total_bayar(biaya_merch=0, diskon_promo=0) : Float` | `+` Public | **Simulasi Overloading:** Menghitung `(harga_satuan * _jumlah_tiket) + biaya_merch - diskon_promo` menggunakan *default parameter*. |
   | **Method** | `cetak_etiket() : String` | `+` Public | Mengurangi kuota tiket yang dipesan dan menghasilkan teks format E-Ticket lengkap. |

   ### 6. Kebutuhan Antarmuka Pengguna (`main_gui.py`)

   Antarmuka desktop berbasis `Tkinter` dikelola oleh class `AplikasiTiketEvent` menggunakan tata letak `.grid()` yang rapi dan terstruktur:

   * **Mode / Tab Pengelolaan (Admin / Pengelola Tiket):** Form pengaturan stok kuota tiket, pembaruan harga dasar tiket, dan tombol tampilan laporan seluruh transaksi.
   * **Panel Informasi Event:** Menampilkan daftar event konser/festival, kategori tiket (Reguler & VIP), harga dasar, fasilitas/gate, serta sisa kuota secara *real-time*.
   * **Panel Form Pemesanan (Pembeli):**
   * Input teks (`Entry`): Nama Pembeli, Nomor HP, Jumlah Tiket, dan Kode Promo.
   * Pilihan kategori (`Radiobutton`): Pilihan Event, Kategori Tiket (`Reguler` / `VIP`), dan Metode Pembayaran (`QRIS` / `M-Banking` / `Minimarket`).
   * Opsi tambahan (`Checkbutton`): Tambah Paket Merchandise.
   * **Panel Aksi & Output:**
   * Tombol **Proses Pemesanan**, **Lihat Riwayat**, dan **Reset Form**.
   * Area teks (`Text`) untuk menampilkan hasil cetak **E-Ticket**, log **Riwayat Pemesanan**, serta **Laporan Transaksi**.
   * Penanganan kesalahan (`try-except`) dan notifikasi dialog (`messagebox`).
