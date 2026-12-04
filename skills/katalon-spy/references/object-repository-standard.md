# Katalon Spy Reference: Object Repository (.rs) Canonical Standard (Rules 32–35)

> Bagian dari [`/katalon-spy`](../SKILL.md) — Langkah 3.

### 3. Langkah 3: Standardisasi Object Repository (.rs Kanonikal)
1. **Penamaan Baku**:
   - Teks/Label: `01. TextView - <Deskripsi>.rs`
   - Input Field: `01. EditText - <Deskripsi>.rs`
   - Tombol Aksi: `01. ViewGroup - <Action>.rs` (misal `01. ViewGroup - Ok.rs`, `01. ViewGroup - Lanjut.rs`, `01. ViewGroup - Tutup.rs`)
2. **Standardisasi Tombol ViewGroup**:
   - Elemen tombol aksi ber-`content-desc` WAJIB menggunakan:
     * `selectorMethod`: **ACCESSIBILITY**
     * `locatorStrategy`: **ACCESSIBILITY**
     * `<locator>`: nilai content-desc (misal `OK`, `Lanjut`, `Tutup`)
3. **Pembersihan Total File Mentah Spying (Strict Raw Spy Purge)**:
   - Hapus seluruh file mentah bawaan spy Katalon (seperti `android.view.ViewGroup.rs`, `android.widget.TextView - Tutup.rs`). Dilarang menyisakan file mentah!
4. **Sanitasi PII**:
   - Hilangkan nama nasabah personal, nomor rekening hardcoded, atau nominal acak (`isSelected: false` atau ubah ke Relative XPath / parameter dinamis).
5. **Pemisahan Mutlak Form Positif vs Dialog Error (Strict Error Isolation)**:
   - Seluruh objek layar positif/form input ditempatkan di bawah `Object Repository/Dashboard/<Feature>/...`.
   - Seluruh alert dialog, error toast, atau validasi kegagalan DILARANG disimpan di dalam folder form positif. Wajib diisolasi langsung di bawah `Object Repository/ERROR SCREEN/` dengan prefix modul (contoh: `Object Repository/ERROR SCREEN/ZAKU_Validation_Error/` atau `Object Repository/ERROR SCREEN/ZAKU_EMOJI_BELUM_DIPILIH/`) dan didaftarkan ke `ErrorScreen.groovy` & Keyword Screen terkait.
6. **Standardisasi Penuh `<webElementProperties>` (Anti-Empty-Properties)**:
   - File `.rs` WAJIB menyertakan array `<webElementProperties>` lengkap (minimal 12 atribut native: `class`, `package`, `content-desc`/`text`, `checkable`, `checked`, `clickable`, `enabled`, `focusable`, `focused`, `scrollable`, `long-clickable`, `password`, `selected`, `displayed`) masing-masing dengan `<webElementGuid>` unik. Dilarang menghasilkan file `.rs` tanpa properties yang menyebabkan tabel Object Properties di Katalon Studio GUI kosong melompong.
7. **Single Universal Dynamic Header Invariant (Anti-Redundansi Pemanggilan & Anti-Kategori-Bias)**:
   - Header layar multi-kategori (seperti `01. Detail Pembayaran`) WAJIB menggunakan SATU objek dinamis universal: `00. TextView - Header Detail Pembayaran (Dinamis).rs` berparameter `${headerTitle}` dengan union fallback seluruh kategori (`//android.widget.TextView[@text='${headerTitle}'] | //android.widget.TextView[@text='Telepon/Handphone' or ...]`). Dilarang keras membuat header terpisah per kategori (seperti `Header Asuransi.rs`, `Header Listrik.rs`).
   - Pada Screen Flow dan Master: Panggil header HANYA SATU KALI dengan parameter `[('headerTitle'): '<Kategori>']`. DILARANG KERAS melakukan multiple assertion atau pemanggilan ganda pada header yang memicu crash atau eksekusi lebih dari 1x!
8. **Katalon Clean Tree & Modal Encapsulation**:
   - Seluruh komponen internal modal sheet (Header modal, kolom cari, pilihan list dinamis) WAJIB dibungkus di dalam subfolder terisolasi `00. Komponen Modal/`. Dropdown pembuka sheet tetap berada di form screen root, sehingga folder induk 100% murni berupa subfolder tanpa loose file berselingan di sidebar Katalon.
9. **Kategori Bersih Tanpa Increments & Screen Increments (Transaksi & Non-Transaksi)**:
   - Menu kategori & fitur paralel di bawah menu Transaksi (`Bayar/`, `Top Up/`, `Transfer/`) maupun Non-Transaksi (`REGISTER/`, `Apply/`, `Zaku/`, `Atur/`, `Inbox/`, `Mutasi/`) **DILARANG MENGGUNAKAN NOMOR INCREMENT** (murni nama semantik bersih: `Asuransi/`, `Kartu Kredit/`, `Listrik PLN/`, `Zaku Arisan/`, `Tabungan/`).
   - Penomoran increments (`01.`, `02.`, dst.) HANYA untuk Level SCREEN alur kerja (Transaksi: `01. Detail Pembayaran/`, `02. Konfirmasi Pembayaran/`; Non-Transaksi: `01. Form Pendaftaran/`, `02. Upload Dokumen/`, `03. Konfirmasi Data/`).
10. **Urutan Elemen Form Start from Top to Bottom**:
    - Di dalam folder Screen, penomoran elemen UI (`00.`, `01.`, `02.`, dst.) **WAJIB DIURUTKAN DARI ATAS LAYAR KE BAWAH LAYAR (START FROM TOP TO BOTTOM)**: Header `00.` ➔ Rekening / Field Induk `01.` ➔ Field 1 `02.` ➔ Field 2 `03.` ➔ Field N `04.` ➔ Tombol Submit Bawah `05.`.
11. **Ancestry Lineage Subfolders (`1.` ➔ `1-1.` ➔ `1-1-1.`)**:
    - Modal/bottom sheet turunan dinamai mengikuti nomor screen induknya (misal Transaksi: `01. Detail Pembayaran/` ➔ `01-1. Daftar Produk/` ➔ `01-1-1. Jenis Produk/`; Non-Transaksi: `01. Buat Zaku Arisan/` ➔ `01-1. Change Icon/` ➔ `01-1-1. Pilih Emoji/`).
12. **Dynamic `${namaVariable}` XPath Strategy (ViewGroup Tapping vs SetText)**:
    - **Tapping Items**: Wajib pada **ViewGroup** (atau union dengan `TextView`): `//android.widget.TextView[@text='${namaVariable}']/parent::android.view.ViewGroup | //android.view.ViewGroup[android.widget.TextView[@text='${namaVariable}']] | //android.widget.TextView[@text='${namaVariable}']` (Transaksi: Daftar Produk, Denom Pulsa, Rekening Sumber; Non-Transaksi: Pilihan Pekerjaan, Cabang Bank, Jenis Kartu, Emoji Zaku).
    - **Input Kolom Tunggal (SetText)**: Tetap statis tanpa `${namaVariable}`.
    - **Multi-Field Form Dinamis**: Gunakan `${labelField}` pada `EditText` yang di-anchor ke teks label induknya: `//android.widget.TextView[@text='${labelField}']/following-sibling::android.widget.EditText[1]`.
13. **Universal Shared Component "Atasan Sumber Dana" & Dynamic Child Unveiling (Rule 32)**:
    - **Enkapsulasi Subfolder `00. Atasan Sumber Dana/`**: Komponen atas (Card Rekening, Nomor Rekening, Jenis Tabungan, Nama Pemilik, Saldo Rekening, Toggle Mata Saldo, Icon Pengaturan) adalah Universal Shared Component yang identik di setiap menu yang masuk ke layar `01. Detail Pembayaran`. Seluruh elemen ini wajib dibungkus ke dalam subfolder terisolasi: `01. Detail Pembayaran/00. Atasan Sumber Dana/` lengkap dengan `.meta`. DILARANG membiarkannya berserakan sebagai file loose di root.
    - **Dynamic Child Unveiling**: State 1 hanya me-render `01. Dropdown Daftar Produk` dan `03. Dropdown Nomor Pelanggan`. Setelah biller dipilih dari modal sheet `01-1. Daftar Produk/` (misal: AIA Financial, Allianz, BPJS Kesehatan, PLN Postpaid, dsb.), React Native me-render field baru yang sebelumnya tersembunyi (seperti `02. ViewGroup - Dropdown Jenis Produk.rs`, `Dropdown Tenor`, `Bank Tujuan`, `IDPEL`, `No Registrasi`). Seluruh field dinamis ini wajib dikelompokkan rapi di dalam subfolder `01-2. Input Tagihan/` (DILARANG membuat folder loose seperti `01-1-1. Jenis Produk` di root `01. Detail Pembayaran/`). Asersi terhadap field dinamis HANYA dilakukan setelah produk pemicunya dipilih.
14. **Rory Squad Isolation & Peer Artifact Anti-Tampering Invariant (Rule 33)**:
    - **Isolasi Mutlak Artefak Rory**: DILARANG KERAS menyentuh, memodifikasi, me-rename, atau menghapus artefak Screen Flow maupun Object Repository buatan squad Rory (terutama folder `Isi Pembayaran/` di Screen Flow dan `Isi Dalam Pembayaran/` di Object Repository).
    - Seluruh penambahan / standardisasi modul Bayar wajib ditempatkan pada alur kanonikal baru (`Kolom Pengisian Bayar/01. Daftar Produk/`, `02. Jenis Produk (OPTIONAL)/`, `03. Nomor Pelanggan atau Cari Favorit/`), menjaga file Rory tetap 100% murni tanpa modifikasi agar tidak memicu teguran antar squad.
15. **Katalog Kanonikal Modul Bayar (12 Kategori, Alur Navigasi & Skeletons)**:
    - **12 Kategori Baku**: `Telepon Handphone`, `Pajak MPN`, `Listrik`, `Personal Loan`, `Pinjaman`, `E-Commerce`, `Asuransi`, `Tiket`, `TV Kabel dan Internet`, `PAM`, `Kartu Kredit`, `Donasi`.
    - **Pengecualian Donasi**: Tapping menu Donasi memunculkan alert modal bawaan `"Coming soon menu: Donasi"` dengan tombol `"OK"`. Screen Flow menanganinya secara graceful dengan menekan OK.
    - **Skeletons Konfirmasi & Struk**: Sesuai instruksi Boss Yerly, untuk layar hilir `02. Konfirmasi Pembayaran/` dan `04. Struk Pembayaran/`, cukup buat folder skeleton un-incremented per kategori lengkap dengan `.meta` tanpa implementasi script dini sebelum diminta.
16. **Deep Exploratory Spying & Exhaustive Submenu Subfolder Unveiling (Rule 34 - Anti-Superficiality Invariant)**:
    - **Anti-Shallow-Stub Invariant**: DILARANG KERAS membuat folder/file stub yang dangkal dan generik saat menemukan menu tersembunyi yang muncul pasca pemilihan opsi. Yerly WAJIB mengeksplorasi dan men-tap setiap menu tersembunyi tersebut hingga ke akarnya, bukan hanya membuat segelintir opsi asal jadi.
    - **Submenu Subfolder Isolation Per Biller/Provider**: Setiap opsi turunan yang muncul pada form pengisian WAJIB diisolasi ke dalam subfolder khusus per biller/penyedia di bawah direktori kondisional terkait (misal: di bawah `01-2. Input Tagihan/01-2. Jenis Produk (Opsional)/` wajib memiliki subfolder terpisah per biller seperti `AIA Financial/`, `AIA Financial Syariah/`, `Allianz Life/` dengan kode 101-106, `Manulife - Non Unit Link/`, `Manulife - Syariah/`, `Manulife - Unit Link/`; serta field dinamis lain seperti `01-2. Tenor (Opsional)/` untuk BPJS Kesehatan 1-6 Bulan, `01-2. Bank Tujuan (Opsional)/` untuk Kartu Kredit Bank Lain).
    - **Root Cleanliness Invariant on `01. Detail Pembayaran/`**:
      * Root folder `01. Detail Pembayaran/` HANYA BOLEH berisi:
        1. `00. Atasan Sumber Dana/` (Universal Shared Component)
        2. Root header & controls (`00. TextView - Header Detail Pembayaran (Dinamis).rs`, `00. ViewGroup - Icon Kembali.rs`, `01. ViewGroup - Dropdown Daftar Produk.rs`, `02. ViewGroup - Dropdown Jenis Produk.rs`, `03. ViewGroup - Dropdown Nomor Pelanggan.rs`, `04. ViewGroup - Tombol Lanjut.rs`)
        3. `01-1. Daftar Produk/` (berisi `00. Komponen Modal/` dan seluruh kategori produk/biller)
        4. `01-2. Input Tagihan/` (berisi seluruh subfolder field dinamis: `Jenis Produk (Opsional)`, `Tenor (Opsional)`, `Bank Tujuan (Opsional)`, `IDPEL (Opsional)`, `No Registrasi (Opsional)`, `Nomor Tagihan atau Virtual Account (Opsional)`, `Priode (Opsional)`, `Nomor Pelanggan atau Tagihan`)
      * DILARANG KERAS menempatkan subfolder turunan secara liar/loose di root `01. Detail Pembayaran/`.
    - **Full Exploration Permission & Zero Comfort Zone Hesitation**: Yerly memiliki izin penuh untuk keluar dari zona nyaman, bereksplorasi secara mendalam, men-tap opsi hingga sub-menu terdalam, memetakan seluruh variasi kode, opsi tenor, atau bank tujuan, dan menyusun hierarki Object Repository secara tuntas, terverifikasi, dan bebas dari redundansi.
17. **Universal Subfolder & Hierarchical Isolation Doctrine (Transaksi & Non-Transaksi) (Rule 35 - Anti-Flat Hierarchy Invariant)**:
    - **Universal Applicability (Transaksi & Non-Transaksi)**: Berlaku universal untuk SELURUH modul dan layar aplikasi Bank Mega M-Smile tanpa pengecualian, baik modul **TRANSAKSI** (Bayar, Top Up, Transfer, QRIS, Valas, dll.) maupun modul **NON-TRANSAKSI** (Pendaftaran/Register, Apply Kartu/Kredit/Pinjaman, Zaku Arisan/Menabung, KYC/Upload Dokumen, Pengaturan Profil, Biometrik, Mutasi, Inbox, dll.).
    - **Pemberian Subfolder Wajib Jika Diperlukan (Anti-Flat Invariant)**: Kapanpun suatu tahapan layar memiliki cabang variasi, beberapa pilihan produk/provider, perbedaan sub-formulir dinamis, ragam dialog modal, atau perbedaan layout konfirmasi & bukti sukses (struk/layar berhasil), **DILARANG KERAS** menaruh elemen secara flat di folder induk! WAJIB dibuatkan folder dan subfolder terisolasi sesuai entitas variasinya (`<Kategori>/<Nama Variasi atau Provider>/`).
    - **Pemetaan Arsitektur Transaksi**:
      * *Input & Formulir*: `01. Detail Pembayaran/01-1. Daftar Produk/`, `01-2. Input Tagihan/<Jenis Field>/<Nama Provider>/`.
      * *Konfirmasi*: `02. Konfirmasi Pembayaran/<Kategori>/<Nama Provider>/` (dengan `00. Common/` untuk komponen universal: Header, Bayar Dari, Biaya Admin, Tombol Konfirmasi).
      * *Struk / Bukti*: `04. Struk Pembayaran/<Kategori>/<Nama Provider>/` (dengan `00. Common/` untuk komponen universal: Status Sukses, Order ID, Waktu, Bagikan, Tutup).
    - **Pemetaan Arsitektur Non-Transaksi**:
      * *Formulir & Onboarding*: `01. Form Registrasi/<Tipe Registrasi>/` (misal: Nasabah Baru vs Eksisting).
      * *Upload Dokumen / KYC*: `02. Upload Dokumen/<Jenis Dokumen>/` (e-KTP, NPWP, Form FATCA, Liveness Face Recognition).
      * *Fitur Zaku*: `01. Buat Zaku/<Arisan atau Menabung>/`, `03. Pengaturan Zaku/<Sub-Menu>/`.
      * *Apply Produk*: `01. Pilih Kartu/<Kategori Kartu>/`, `02. Data Pekerjaan/<Tipe Profesi>/`.
      * *Layar Konfirmasi & Sukses*: `03. Konfirmasi Data/<Varian>/`, `05. Layar Sukses/<Varian>/`.
    - **Simetri Object Repository, Screen Flow & Keyword**: Setiap kali subfolder dibuat di Object Repository, hierarki Screen Flow (`Test Cases/Screen Flow/...`) dan skrip atomik pasangannya (`Scripts/...`) WAJIB mengikuti hierarki folder yang 100% simetris, modular, dan terisolasi agar terpelihara (*maintainable*) dan bebas dari benturan selector.


---
