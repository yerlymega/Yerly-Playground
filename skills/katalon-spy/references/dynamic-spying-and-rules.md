# Katalon Spy Reference: Dynamic Spying & Hidden Element Unveil (Rules 26–51)

> Bagian dari [`/katalon-spy`](../SKILL.md) — Langkah 2.

### 2. Langkah 2: Dynamic Spying & Hidden Element Unveil
1. **Inspeksi Elemen Non-Teks & Ikon**:
   - Terapkan 10 kriteria inspeksi (Accessibility ID, Resource ID, clickable, parent ViewGroup wrapper, sibling anchor).
   - `text = ""` BUKAN berarti elemen tidak bisa diautomasi!
2. **Doktrin Dynamic State Spying (Setter First)**:
   - Dilarang hanya mengambil 1x dump statis kosong!
   - Pada form input (Cari Favorit, nominal, nomor tagihan), tombol aksi bawah (`Ok` atau `Lanjut`) tersembunyi (*hidden*) dalam keadaan kosong.
   - Lakukan siklus 3 tahap:
     * *Capture Awal*: Ambil layout dan input fields awal.
     * *Setter Data*: Masukkan data uji via ADB/Appium/Katalon.
     * *Secondary Capture*: Turunkan keyboard dan ambil dump XML sekunder untuk meng-capture tombol aksi yang baru tersingkap (`01. ViewGroup - Ok`).
3. **Doktrin Empirical Multi-Modal Spying (Anti-Ngawang Invariant)**:
   - Dilarang keras berasumsi atau menebak-nebak tipe elemen UI (*anti-ngawang*):
     * **Date / Calendar Picker**: Jangan asumsikan sebagai raw `EditText` yang menerima `setText()`. Lakukan tapping pada trigger untuk menyingkap modal/bottom-sheet pemilih tanggal (contoh: modal *"Setiap Tanggal"* angka 1 s/d 28) dan buat relative locator dinamis `//android.widget.TextView[@text='Setiap Tanggal']/following::android.widget.TextView[@text='${tanggal}']`.
     * **Syarat & Ketentuan (SnK) Full-Screen**: Tap tautan atau checkbox SnK untuk menyingkap modal terms lengkap. Verifikasi floating action button `Scroll to bottom` dan tombol `Setuju & Lanjutkan`.
     * **Change Icon & Emoji Picker**: Tap tombol edit icon untuk menyingkap modal *"Pilih Gambar Zaku"* (Emoji / Galeri), buka layar *"Pilih Emoji"*, uji search field, dan tangkap item grid dinamis via `content-desc` (`//*[@content-desc='${emoji}']`).
     * **Validation Alert Interception**: Lakukan uji submit kosong untuk menyingkap modal dialog validasi (misal: *"Pastikan Anda telah mengisi semua informasi..."*) beserta tombol konfirmasinya (`Ok`).
     * **Sibling-Anchor for Identical Card Buttons**: Jika dalam satu layar terdapat kartu berulang dengan tombol aksi yang memiliki teks kembar identik (misal: 3 kartu produk masing-masing memiliki tombol `Buat Zaku `), WAJIB mengikat tombol ke header kartunya via relative sibling XPath:
       `//android.widget.TextView[@text='${cardTitle}']/following::android.widget.Button[normalize-space(@text)='${buttonText}'][1]`.
      * **Nested Settings Bottom-Sheet & Multi-Level Sub-Menu Reconnaissance**: Ketika suatu modul memiliki menu pengaturan (*gear icon* atau titik tiga `⋮` di header), DILARANG berhenti hanya pada level tombol pembukanya. Wajib melakukan ekspedisi berjenjang: (1) Capture root bottom sheet beserta seluruh menu aksinya; (2) Tap masuk ke setiap sub-menu untuk meng-capture form dan modal dalamnya (Edit form, dropdown sumber dana, month picker statement, konfirmasi destruktif Tutup); (3) **Katalon Clean Tree Invariant (Anti-Interleaved Sidebar Clutter)**: Karena Katalon Studio mengurutkan file `.rs` dan folder secara alfabetis murni tanpa pemisahan grup (sehingga file `.rs` dan subfolder berselingan berantakan), SELURUH tombol/elemen root menu bottom sheet WAJIB dibungkus ke dalam 1 subfolder terisolasi: `00. Menu <Nama Layar>/` (misal: `03. Pengaturan Zaku/00. Menu Pengaturan Zaku Arisan/`), sehingga folder induk 100% murni hanya berisi subfolder; (4) Buat subfolder kanonikal 1:1 di bawah folder pengaturan terkait (misal: `01. Edit Zaku/`, `02. Ganti Sumber Dana Autodebet/`, `03. Unduh e-Statement/`, `04. Tutup Zaku/`) lengkap dengan `.meta`; (5) Pastikan aksi destruktif (seperti konfirmasi Tutup) di-tap Batal/Close agar device kembali ke state aman.
4. **Doktrin Dynamic State Unveiling & Exhaustive Selection Spying Invariant (Rule 26)**:
   - **Lintas Domain (Transaksi & Non-Transaksi)**: Wajib berlaku mutlak untuk seluruh form finansial (Bayar, Top Up, Transfer, QRIS, Investasi) maupun non-finansial (Apply Rekening/KK, Registrasi NTP, Profil, Zaku, dsb).
   - **Anti-Static-Form Myopia**: Dilarang keras mengasumsikan struktur form hanya dari tampilan default kosong (State 1). Komponen dinamis React Native baru di-mount pasca-pilihan opsi tertentu (*dynamically unveiled conditional mounting*).
   - **Mandatory Exhaustive Selection Testing (Memancing Hidden Fields)**: Penguji/Yerly WAJIB secara aktif men-tapping dan menguji opsi pada setiap dropdown/radio/toggle untuk memancing munculnya field-field bersyarat:
     * `01-2. Bank Tujuan (Opsional)/`: Muncul seketika saat memilih opsi `KARTU KREDIT BANK LAIN` pada modul Kartu Kredit, membuka bottom sheet / modal `Pilih Bank` (ANZ, BCA, BNI, BRI, CIMB, Mandiri, dll).
     * `01-2. IDPEL (Opsional)/`: Label field/content-desc bertransformasi menjadi `IDPEL` saat memilih `PLN Postpaid` pada modul Listrik.
     * `01-2. No Registrasi (Opsional)/`: Label field/content-desc bertransformasi menjadi `No Registrasi` saat memilih `PLN Non Taglis` pada modul Listrik.
     * `01-2. Nomor Tagihan atau Virtual Account (Opsional)/`: Muncul saat memilih biller E-Commerce / VA.
     * `01-2. Priode (Opsional)/`: Muncul saat memilih tagihan berkala seperti PBB / Pajak.
     * `01-2. Jenis Produk (Opsional)/`: Muncul saat memilih biller asuransi tertentu (misal: AIA Financial ➔ Premi).
   - **Strict Zero Hasty Folder Purging**: Dilarang keras menghapus folder Object Repository atau menilainya "orphan/tidak terpakai" sebelum membuktikan apakah field tersebut muncul pasca-interaksi dinamis.
5. **Doktrin Safe In-App Navigation & Anti-App-Exit Protocol (Rule 27 - Anti-Blind-pressBack)**:
   - **Bahaya Fatal App Exit**: DILARANG KERAS menggunakan hardware BACK (`Mobile.pressBack()`, `adb shell input keyevent 4`, Appium `press_key(4)`) untuk berpindah antar menu atau keluar dari layar/modal saat spying! Pada React Native Android, menekan BACK saat form/modal sudah tertutup akan langsung melempar aplikasi M-Smile keluar ke launcher (`com.miui.home`), merusak sesi spying dan menggagalkan penelusuran seluruh menu lainnya ("ga semua bayar ke spy").
   - **Mandatory In-App Anchor Return**: Untuk kembali ke menu induk, WAJIB men-tap elemen in-app resmi:
     * Tombol Kembali di Header: `00. ViewGroup - Icon Kembali` (`accessibility-id: Kembali` atau relative XPath `//android.view.ViewGroup[@content-desc='Kembali']` / icon back `<`).
     * Penutup Modal/Sheet: Tombol `Tutup`, `Batal`, `Icon X`, `OK`, atau tap safe backdrop.
     * Dismiss Keyboard: Native `Mobile.hideKeyboard()` atau `keyevent 111` (Escape), BUKAN `keyevent 4`!
   - **Foreground & Menu Anchor Verification**: Sebelum men-tap menu berikutnya dalam loop penelusuran (seperti 12 menu Bayar), WAJIB memvalidasi bahwa header menu induk sudah ter-render kembali di UI (`doWaitForScreen` / `verifyElementExist` pada anchor `Bayar`), dan pastikan package foreground tetap `com.bankmega.msmile` / `com.bankmega.msmile.dev`.
6. **Doktrin Mandatory Negative Reconnaissance & Hidden Error State Spying Invariant (Rule 43)**:
   - **Anti-Happy-Path-Only Spying**: DILARANG KERAS hanya melakukan spying pada kondisi sukses/terisi lengkap. Penguji/Yerly WAJIB secara aktif memicu skenario negatif (*negative reconnaissance*):
     * Tap submit/aksi (`Buat Zaku`, `Lanjut`, `Bayar`) saat kolom wajib masih kosong.
     * Biarkan persetujuan/SnK belum dicentang.
     * Masukkan karakter ilegal/nominal di bawah batas.
   - **Tangkapan Tiga Wujud Penolakan UI**:
     1. **Hidden Inline Red Validation Text**: Teks error merah di bawah input field (`Nama wajib diisi`, `Nominal wajib diisi`) dan border merah.
     2. **Validation & SnK Alert Dialogs**: Dialog popup peringatan (`Pastikan Anda telah mengisi semua informasi serta menyetujui Syarat & Ketentuan Zaku`) beserta tombol aksi (`Ok`).
     3. **Backend / API Stop-Point Barriers**: Dialog error dari backend (Rule 39 / Rule 41).
   - **Standarisasi OR Otomatis**: Seluruh elemen penolakan ini langsung disimpan ke Object Repository (lokal form atau `ERROR SCREEN/`) sehingga seluruh Negative Test Case di Datacore SSOT dapat diotomasi tanpa meraba-raba wujud penolakannya.
7. **Doktrin Mandatory Deep-Scroll Viewport Exhaustion & Multi-Level Sub-Menu Spying Invariant (Rule 44)**:
   - **Mandatory Viewport Scroll-To-Bottom Exhaustion**:
     * DILARANG KERAS hanya menginspeksi viewport pertama (atas). Pada layar dashboard, form panjang, atau daftar transaksi, agen WAJIB melakukan swipe vertikal ke bawah secara bertahap hingga menyentuh batas terbawah (*scroll to bottom exhaustion*).
     * Setiap card, banner, riwayat transaksi, tombol aksi bawah, atau empty state yang baru terlihat setelah di-scroll WAJIB di-dump dan dibuatkan file `.rs` kanonikalnya.
   - **Exhaustive Multi-Level Sub-Menu Exploration**:
     * Saat menemukan menu pengaturan (icon gear `⚙️`, titik tiga `⋮`, bottom sheet multi-opsi), DILARANG berhenti pada tombol/sheet pembuka saja.
     * Buka dan masuki seluruh sub-menu di dalamnya satu per satu (`Edit Zaku`, `Atur Autodebet`, `Edit Target`, `Unduh e-Statement`, `Tutup Zaku`), inspeksi setiap form/field/modal di dalamnya, dan buatkan subfolder kanonikal berjenjang lengkap dengan `.meta`.
     * Tutup/batalkan secara non-destruktif (`Close`, `Batal`, `Back`) sebelum mengeksplorasi sub-menu berikutnya.
   - **Sinkronisasi SOM & Helper**:
     * Seluruh selector sub-menu wajib didaftarkan ke Screen Object Model (`Keywords/screens/*Screen.groovy`) dan Helper (`Keywords/helpers/*Helper.groovy`).
   - **Doktrin Strict Depth-First Branching Invariant (Rule 45 - Anti-Bolak-Balik Nested Screen Exploration)**:
     * *Layar Induk Diamankan*: Seluruh kolom di layar induk disimpan terlebih dahulu sebagai Tapping Objects (`01. ViewGroup - Kolom 1`, `02. Kolom 2`, dst.).
     * *Selesaikan Cabang Tuntas 100%*: Tap Kolom 1 $\rightarrow$ Layar Dalam 1 terbuka $\rightarrow$ TUNTASKAN top-to-bottom seluruh elemen di dalamnya $\rightarrow$ simpan ke subfolder kanonikal berjenjang `01-1. <Nama Sub-Screen 1>/` (beserta `.meta`) $\rightarrow$ tutup via tombol in-app resmi (`Tutup`/`Batal`).
     * *Tandai Selesai & Dilarang Melompat Balik*: Begitu ditutup, Cabang 1 terkunci selesai 100%. DILARANG KERAS kembali atau melompat bolak-balik ke Kolom 1 lagi!
     * *Pindah Sekuensial ke Kolom 2*: Baru setelah Cabang 1 beres total, masuk ke Kolom 2, tuntaskan sampai akar, simpan ke `02-1. ...`, tutup. Begitu seterusnya hingga seluruh kolom selesai tanpa ada yang ditinggalkan setengah jalan (*zero partial abandonment*).
   - **Doktrin Strict Linear Single-Pass Setter Protocol (Rule 46 - Anti-Yo-Yo EditText & Token-Saving Discipline)**:
     * *Sequential Single-Pass*: Pada form dengan $N$ field `EditText`, pengisian WAJIB berjalan linier satu arah dari atas ke bawah: Field 1 $\rightarrow$ Field 2 $\rightarrow$ Field 3 $\rightarrow$ dst.
     * *1 Aksi Tuntas per Field*: Tap field $\rightarrow$ `Mobile.setText` $\rightarrow$ commit nilai via `pressKeyCode('ENTER')` atau `hideKeyboard()`. DILARANG KERAS melompat kembali ke field sebelumnya (*anti-yo-yo*).
     * *The Golden Triad Keyboard Handling*: DILARANG KERAS menggunakan blind `pressBack()` untuk menutup keyboard. Gunakan: `ENTER` (validasi React Native) $\rightarrow$ `hideKeyboard()` $\rightarrow$ verifikasi tombol aksi target (`Lanjut`/`Ok`) sudah terlihat di viewport.
     * *Single Evidence & Single Dump (Token Economy)*: DILARANG dumping DOM atau jepret screenshot saat keyboard masih menutupi layar. Ambil SATU kali screenshot form terisi lengkap (*State 3: Fully Populated*) tepat setelah keyboard tertutup dan tombol aksi tersingkap, lalu lakukan SATU kali dump XML sekunder untuk meng-capture tombol aksi yang baru muncul.
     * *Prinsip State Change*: 1 Aksi State Change = 1 Verifikasi. Hentikan looping dumping XML tanpa perubahan aksi nyata yang memboroskan konteks dan token!
   - **Doktrin Delta Spying on Post-Child Return Flow Protocol (Rule 47 - Anti-Redundant Spying & Conditional Mounting)**:
     * *Navigasi Balik Membawa Data*: Ketika mengetuk kolom nomor di layar utama $\rightarrow$ masuk modal `Cari Favorit` $\rightarrow$ input nomor $\rightarrow$ klik `OK` $\rightarrow$ kembali ke layar utama membawa data yang terisi.
     * *Bukan Spying Ulang dari Nol (Anti-Redundant)*: DILARANG meng-spy ulang elemen statis State 1 (Header judul, Icon Kembali, Card Rekening). Objek ini tetap sama!
     * *Tiga Fokus Delta Spying (State 3: Fully Populated)*:
       1. **Getter Nilai yang Terbawa**: Objek getter pembaca teks nilai nomor (misal `01. TextView - Value Nomor Handphone.rs`).
       2. **Elemen Dinamis yang Baru Muncul (Conditional Mounting)**: Elemen yang baru ter-render pasca data terbawa (misal Grid Denom Pulsa 5k-100k yang baru muncul setelah provider terdeteksi dari nomor HP, atau sub-produk).
       3. **Tombol Aksi yang Menjadi Aktif**: Tombol submit (`Lanjut`/`Bayar`) yang di State 1 disabled/hidden, kini berubah aktif (`clickable: true`).
     * *Unmask Saldo Sumber Dana & 1 Screenshot UAT*: Wajib tap icon mata toggle saldo di Card Rekening Sumber $\rightarrow$ ambil SATU kali screenshot resmi UAT State 3 sebelum menekan `Lanjut`.
     * *Pemisahan Modular Screen Flow*: Modal anak mengembalikan Map data $\rightarrow$ Screen Flow layar utama menerima Map tersebut dan memvalidasi kehadirannya di UI.
    - **Doktrin Strict Test Artifact Name Sanitization & Anti-Quote Invariant (Rule 48 - Katalon Generator Collision Prevention)**:
      * *Larangan Mutlak Karakter Petik & Simbol Terlarang*: DILARANG KERAS menggunakan tanda petik tunggal (`'`), tanda petik ganda (`"`), backticks (``` ` ```), dollar (`$`), dan simbol ilegal (`/`, `\`, `:`, `*`, `?`, `<`, `>`, `|`) di dalam nama Test Case (`.tc`), Screen Flow, tag XML `<name>`, maupun folder `Scripts/` dan `Test Cases/`.
      * *Penyebab Katalon Crash*: Generator internal Katalon membuat file runner di `Libs/S*.groovy` dengan membungkus nama Test Case menggunakan string literal `'...'` tanpa escaping (`new TestCaseBinding('...' + tcName + '', [:])`). Jika nama Test Case mengandung tanda petik `'` (misal `Fitur'AturSumberDana'`), string literal tertutup prematur dan memicu compilation error fatal `Groovy:expecting ')', found ...` dan `expecting an identifier, found '['`.
      * *Sanitasi Baku*: Setiap nama dari User Story / Datacore SSOT yang bertanda petik WAJIB dibersihkan ke PascalCase murni: `Fitur 'Atur Sumber Dana'` -> `FiturAturSumberDana`, `Klik 'Lihat Semua'` -> `KlikLihatSemua`, `Pilih 'Nanti Saja'` -> `PilihNantiSaja`.
    - **Doktrin Strict Dynamic Modal Account Selection & Resilient Identifier Normalization Invariant (Rule 49)**:
      * *Dilema Rekening Host vs UI*: Host AS400 menyimpan rekening 15 digit (berawalan `0`, e.g. `099990000123456`), sedangkan frontend M-Smile menampilkan 14 digit tanpa nol (e.g. `99990000123456`). Strict matching `contains(@text, '099990000123456')` PASTI gagal karena string 14 digit di layar tidak mengandung string 15 digit.
      * *Auto-Strip Leading Zero*: Keyword pemilih rekening WAJIB menormalisasi input via `raw.replaceFirst('^0+', '')`. Substring `99990000123456` dijamin mencocokkan baik tampilan 14 digit maupun 15 digit.
      * *Anti-Index Poisoning*: DILARANG melempar nomor rekening mentah ke variabel `${index}` XPath (`['nomorRekening': norek, 'index': norek]`) yang meracuni index menjadi ke-10 triliun. Deteksi tipe input: numeric index (1-99) masuk ke `targetIndex`, nomor rekening masuk ke `targetNorek`.
      * *Locator Baku Modal*: Gunakan fallback bertingkat: `//*[contains(@text, '${nomorRekening}')] | //android.widget.TextView[@text='Pilih Sumber Dana']/following::android.view.ViewGroup[.//android.widget.TextView][${index}] | //android.widget.TextView[@text='Pilih Sumber Dana']/following::android.view.View[.//android.widget.TextView][${index}]`.
      * *Resilient Fallback*: Jika pencarian by norek gagal, lakukan fallback otomatis ke kartu pertama (`index [1]`) dengan `KeywordUtil.markWarning(...)`.
    - **Doktrin Strict Object Repository XML Character Escaping & Parser Integrity Invariant (Rule 50 - P0 Invariant)**:
      * *XML Parser Crash & Silent Failure*: File `.rs` adalah dokumen XML murni (`<MobileElementEntity>`). Karakter reserved XML seperti ampersand (`&`), kurung sudut (`<`, `>`), tanda petik ganda (`"`), dan tanda petik tunggal (`'`) yang ditulis mentah tanpa escaping (terutama `&` pada teks seperti `'Syarat & Ketentuan'`, `'Ubah Gambar & Nama'`, `'Setuju & Lanjutkan'`) akan membuat parser XML (SAX/DOM) internal Katalon crash seketika (`not well-formed (invalid token)`).
      * *Gejala Runtime*: `findTestObject(...)` gagal me-load objek (return null/dummy), `waitForElementPresent` selalu bernilai `false`, dialog/modal tidak tertutup, dan alur selanjutnya mengalami crash fatal `StepFailedException: Object ... not found` karena elemen terhalang di belakang modal.
      * *Tabel Wajib XML Entity Escaping*: `&` WAJIB di-escape menjadi `&amp;`, `<` menjadi `&lt;`, `>` menjadi `&gt;`, `"` menjadi `&quot;`, `'` menjadi `&apos;`.
      * *Resilient Button Locators*: Gunakan pencarian toleran spasi dan multi-tag: `//*[normalize-space(@text) = '...' or contains(@text, '...')] | //android.view.ViewGroup[@clickable='true'][.//*[contains(@text, '...')]]`.
      * *Automated Audit*: `audit_redundancy.py` (`/audit`) WAJIB memvalidasi parsing XML seluruh file `.rs` dengan `ET.parse()` dan memblokir file korup sebelum pengujian dijalankan.
    - **Doktrin Strict Time-Critical Screen & Fast-Path Action Protocol on Countdown Timers (Rule 51 - P0 Invariant)**:
      * *Bahaya Fatal Layar Perishable*: Layar verifikasi OTP, Kirim SMS, atau otentikasi 2FA memiliki TTL ketat (2-3 menit). Jika hitungan mundur habis, backend membatalkan sesi dan melempar error `[66]` (Batas waktu SMS/OTP berakhir).
      * *Kendala UI Ticks React Native*: Teks countdown yang berdetik setiap detik menyebabkan UI Automator gagal mendapatkan idle state (`ERROR: could not get idle state`).
      * *Larangan Keras Stalling*: DILARANG KERAS melakukan dumping XML berulang-ulang, multi-pass inspection, atau berlama-lama merenung saat countdown berjalan.
      * *Fast-Path Action Priority*: Langsung picu pemicu aksi/bypass (tap `KIRIM SMS`, picu endpoint bypass OTP `curl <INTERNAL_DEV_SMS_RESET_ENDPOINT>`, isi OTP linier, dan tap `LANJUT`).
      * *Watchdog 60 Detik*: Jika waktu tersisa $\le 60$ detik, batalkan seluruh probing sampingan dan tuntaskan alur submit seketika.

---
