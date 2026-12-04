# Katalon Spy Reference: Atomic Screen Flow & Calling-Only Master

> Bagian dari [`/katalon-spy`](../SKILL.md) — Langkah 4 & Langkah 5.

### 4. Langkah 4: Sintesis Atomic Screen Flow & The Golden Triad Keyboard Handling
1. **Aturan Atomic Generation (Rule 10)**:
   Wajib membuat 4 file secara simultan:
   - `Test Cases/Screen Flow/<Modul>/<Screen>.tc`
   - Folder `Scripts/Screen Flow/<Modul>/<Screen>/`
   - `Script<Timestamp>.groovy`
   - `Script<Timestamp>.groovy.meta`
2. **Doktrin 3-State Form Lifecycle**:
   - **State 1 (Default)**: Ambil screenshot baseline form kosong saat Entry Anchor tampak.
   - **State 2 (Mengisi Satu Persatu)**: Isi sekuensial (Biller ➔ Sub-produk ➔ Modal input).
   - **State 3 (Terisi Semua)**: Ambil screenshot verifikasi seluruh kolom terisi SEBELUM menekan tombol Lanjut!
3. **Adaptive Dual-State Routing Invariant (First-Time User vs Existing User)**:
   Pada modul perbankan yang memiliki fase Onboarding vs Dashboard (seperti Zaku, Investasi, Tabungan Rencana):
   - **State 1 (Belum Punya / First Time)**: Deteksi layar Onboarding/Pembuatan Pertama (misal `Selamat datang Di Zaku!`), lalu scroll & tap tombol buat produk yang dipilih.
   - **State 2 (Sudah Punya / Existing)**: Deteksi Dashboard Khusus Produk (misal `Dashboard Zaku ALL`), tap tombol `Tambah`, lalu pilih produk pada modal bottom-sheet.
   - Flow pembuka WAJIB adaptif terhadap kedua state ini agar runner regresi stabil di semua akun penguji multi-user.
4. **The Golden Triad Keyboard Handling & Commit Validation Invariant**:
   Untuk mencegah bug validasi *"Silahkan Input Nomor yang Valid"*, terapkan pola wajib:
   ```groovy
   // 1. Setter Teks
   Mobile.setText(findTestObject('.../01. EditText - Input Nomor'), nomorPelanggan, timeoutDuration)

   // 2. Opsi 1 (Primary) — Keyboard Ceklis (KeyCode 66 / ENTER)
   // Menurunkan keyboard TANPA memicu Android Back sehingga modal tetap terbuka & tombol Ok tersingkap
   Mobile.pressKeyCode('ENTER', FailureHandling.OPTIONAL)
   Mobile.hideKeyboard(FailureHandling.OPTIONAL)

   // 3. Komitmen Nilai Wajib via Tombol Ok
   TestObject btnOk = findTestObject('.../01. ViewGroup - Ok')
   boolean okTapped = false

   if (Mobile.waitForElementPresent(btnOk, 3, FailureHandling.OPTIONAL)) {
       if (screenshotPath && screenshotCounter) {
           Mobile.takeScreenshot(screenshotPath + String.format('%02d.png', screenshotCounter.getAndIncrement()))
       }
       Mobile.tap(btnOk, timeoutDuration, FailureHandling.OPTIONAL)
       okTapped = true
       KeywordUtil.logInfo("Tombol Ok berhasil di-tap. Event commit validasi tereksekusi.")
   }

   // 4. Opsi 2 (Recovery) — Re-Open Modal jika Ok terlewat
   if (!okTapped) {
       KeywordUtil.logInfo("Recovery: Re-tap dropdown nomor pelanggan untuk membuka kembali modal dan menekan Ok.")
       TestObject dropdownTrigger = findTestObject('.../01. ViewGroup - Dropdown Nomor')
       Mobile.tap(dropdownTrigger, timeoutDuration, FailureHandling.OPTIONAL)
       Mobile.delay(1)
       if (Mobile.waitForElementPresent(btnOk, 3, FailureHandling.OPTIONAL)) {
           Mobile.tap(btnOk, timeoutDuration, FailureHandling.OPTIONAL)
           KeywordUtil.logInfo("Recovery Sukses: Tombol Ok berhasil di-tap.")
       }
   }
   ```
5. **Doktrin Verifikasi Matematika Transaksi & Saldo AIO via VerificationHelper**:
   - Seluruh verifikasi data numerik, teks, dan rekonsiliasi matematika keuangan WAJIB dipusatkan All-In-One (AIO) pada `helpers.VerificationHelper`.
   - **Formula 1 (Total Transaksi pada Form Konfirmasi / Struk)**:
     ```groovy
     long nominalVal    = TextNormalizer.extractNumericValue(textNominal)
     long adminVal      = TextNormalizer.extractNumericValue(textAdmin)
     long actualTotal   = TextNormalizer.extractNumericValue(textTotal)
     long expectedTotal = nominalVal + adminVal

     VerificationHelper.verificationNumeric(
         "Total Pembayaran",
         expectedTotal,
         actualTotal
     )
     ```
   - **Formula 2 (Verifikasi Teks, Biller & Field Non-Numerik)**:
     Untuk verifikasi kecocokan teks antar-layar (misal nama biller, nomor tagihan, status transaksi):
     ```groovy
     // Mode FAILED (Critical Field):
     VerificationHelper.verificationValidationText("Nama Biller", expectedBiller, actualBiller)
     // Atau untuk multi-field perbandingan struktur:
     VerificationHelper.verificationMatch("Nomor Pelanggan", expectedNomor, actualNomor)
     // Mode WARNING (Non-Critical Field):
     VerificationHelper.verificationValidationTextWarning("Field Opsional", expectedVal, actualVal)
     // Mode Masked Number (Rekening / Kartu):
     VerificationHelper.verificationMaskedNumber("Nomor Rekening Sumber", expectedRek, actualRek)
     ```
     *DILARANG KERAS menggunakan method fiktif seperti `verificationText` atau `verificationMasked`.*
   - **Formula 3 (Ledger Saldo Rekening & Penanganan Defect Staging / Saldo Belum Terpotong)**:
     Pada pengujian yang memverifikasi mutasi/saldo akhir (`Saldo Akhir == Saldo Awal - Total Pembayaran`):
     Jika saldo di environment UAT/staging belum terpotong (misal karena mock biller, core banking sandbox delay, atau defect dev):
     * **DILARANG KERAS** menggunakan `STOP_ON_FAILURE` keras yang mematahkan seluruh rangkaian regresi!
     * Wajib menyematkan inline comment dokumentasi defect dan warning log resmi:
     ```groovy
     // ===================================================================================================
     // ⚠️ CATATAN DEFECT / STAGING MOCK:
     // Disini jika saldo tidak berubah (Saldo Awal == Saldo Akhir), ini indikasi defect backend / mock biller UAT.
     // Nunggu dev fixing aja. Eksekusi tetap lanjut (Warning Mode) agar tidak memblokir regresi tim.
     // ===================================================================================================
     if (actualSaldoAkhir == actualSaldoAwal) {
         KeywordUtil.markWarning("⚠️ [DEV DEFECT / STAGING]: Saldo tidak berkurang setelah transaksi! Saldo Awal (${actualSaldoAwal}) == Saldo Akhir (${actualSaldoAkhir}). Menunggu dev fixing.")
     } else {
         long expectedSaldoAkhir = actualSaldoAwal - actualTotal
         VerificationHelper.verificationNumericWarning(
             "Verifikasi Potongan Saldo",
             expectedSaldoAkhir,
             actualSaldoAkhir
         )
     }
     ```
   - **Pelaporan Lokasi Wajib**: Di akhir eksekusi, Yerly wajib melaporkan ke Boss Yerly path file & nomor baris persis di mana saldo tidak terpotong beserta rincian angkanya.
   - **Purity Invariant**: Seluruh logika matematika dan asersi ini **HANYA BERJALAN DI SCREEN FLOW & KEYWORDS**. Master Test Case tetap 100% Calling-Only murni tanpa kalkulasi inline!
6. **Doktrin Zero-Keyboard Screenshot Invariant (Clean Viewport — Transaksi & Non-Transaksi)**:
   - DILARANG KERAS mengambil screenshot bukti transaksi / registrasi / form pengisian saat keyboard virtual masih aktif menutupi layar.
   - Panggil `Mobile.hideKeyboard(FailureHandling.OPTIONAL)`, verifikasi tombol target bawah terlihat in-view (dengan fallback keycode 66 ENTER / Done jika perlu), dan BARU panggil `Mobile.takeScreenshot(...)` tepat sebelum tombol aksi di-tap!
7. **Doktrin Eye-Toggle Multi-Step Screenshot Protocol (Masked vs Unmasked — Transaksi & Non-Transaksi)**:
   - Jika layar memuat informasi sensitif bermasker (Saldo Rekening / Nomor Kartu / PIN / Password `••••••••`), screenshot WAJIB diambil 2 tahap:
     * **Step 1 (Masked Baseline)**: Screenshot saat nilai masih bertitik-titik (`••••••••`).
     * **Aksi**: Tap `01. ViewGroup - Icon Mata Saldo` (atau icon toggle mata terkait).
     * **Step 2 (Unmasked Evidence)**: Screenshot saat angka/karakter riil sudah terlihat (`Rp 10.000.000` / nilai asli) untuk audit matematika saldo awal ($S_0$) / saldo akhir ($S_{\text{final}}$) atau validasi pengisian.
8. **Validasi AST Groovy**:
   Pastikan keseimbangan kurung kurawal (`brace depth == 0`).

---

---

### 5. Langkah 5: Orkestrasi Master Test Case (100% Calling-Only Purity)
1. **Master Test Case Murni Orkestrator**:
   HANYA memanggil Screen Flow secara sekuensial menggunakan `Mobile.callTestCase(...)`.
2. **ZERO Inline UI Logic & ZERO Inline Reconciliation**:
   - Dilarang keras membuat `new TestObject()`, `findTestObject()`, `Mobile.tap()`, `Mobile.setText()`, atau asersi langsung di Master.
   - Dilarang keras melakukan rekonsiliasi data silang (seperti `BayarDetailScreen.verifyConfirmationMatchesReceipt(dataKonfirmasi, dataStruk)`) langsung di Master! Cukup teruskan Map `dataKonfirmasi` ke Screen Flow `Struk Pembayaran` via parameter `'konfirmasiData': dataKonfirmasi`. Screen Flow `Struk Pembayaran` yang bertanggung jawab memanggil rekonsiliasi.
   - Dilarang keras men-tap tombol penutup struk (`btnTutupStruk`) langsung di Master! Penutupan struk kembali ke Dashboard sepenuhnya dibungkus di dalam Screen Flow `Struk Pembayaran`.
3. **Teardown Aman di Blok `finally`**:
   Wajib menutup dengan `ResetToDashboardUtil.resetToDashboard()` agar device selalu kembali ke HomeScreen.
4. **Mandatory Positive E2E Baseline Sequence (Khusus Transaksi Finansial)**:
   Pada setiap Master Test Case Positif Transaksi Finansial (Bayar, Top Up, Transfer, dll.), alur orkestrasi **WAJIB MENYERTAKAN LENGKAP** sequence baseline otentikasi & capture saldo awal sebelum masuk ke transaksi:
   *(DILARANG melompati `Halaman Login` atau langsung loncat ke `Akun Saya` tanpa `Dashboard`!)*
   ```groovy
   // 0. Launch Application
   AppManager.launchMainApp()

   // 1. Login / Halaman Login
   Mobile.callTestCase(
       findTestCase('Test Cases/Screen Flow/Login/Halaman Login'),
       ['passwordLogin': passwordLogin, 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
       FailureHandling.STOP_ON_FAILURE
   )

   // 2. Dashboard
   Map dashboardData = Mobile.callTestCase(
       findTestCase('Test Cases/Screen Flow/Dashboard Folder/Dashboard'),
       ['nomorRekeningSumber': nomorRekeningSumber, 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
       FailureHandling.STOP_ON_FAILURE
   )

   // 3. Akun Saya (Cari Rekening & Unmask Saldo)
   Map akunSayaData = Mobile.callTestCase(
       findTestCase('Test Cases/Screen Flow/Dashboard Folder/Akun Saya'),
       ['nomorRekeningSumber': nomorRekeningSumber, 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
       FailureHandling.STOP_ON_FAILURE
   )

   // 4. Detail Tabungan (Baseline Saldo Awal & Verifikasi Rekening)
   Map detailTabunganData = Mobile.callTestCase(
       findTestCase('Test Cases/Screen Flow/Dashboard Folder/Akun Saya Folder/Detail Tabungan'),
       [
           'nomorRekeningSumber' : nomorRekeningSumber,
           'dataRekening'        : dashboardData?.dataRekening,
           'dataRekeningAkunSaya': akunSayaData?.dataRekeningAkunSaya,
           'screenshotPath'      : screenshotPath,
           'screenshotCounter'   : screenshotCounter
       ],
       FailureHandling.STOP_ON_FAILURE
   )

   // 5. Reset to Dashboard (Kembali ke Dashboard Bersih)
   ResetToDashboardUtil.resetToDashboard()

   // 6. BARU masuk ke Screen Flow Modul Transaksi (Top Up dan Bayar / dll.)
   ```
5. **Doktrin 1:1 Clean Menu Variables & Bank Mega Standard `getVar`**:
   Seluruh variabel pada Master Test Case WAJIB memetakan secara **1:1 bersih** terhadap nama variabel pada tab **Variables** Katalon Studio menggunakan closure helper berparameter baku `getVar`:
   ```groovy
   def getVar = { String name, Object defaultValue = '' ->
       return binding.hasVariable(name) && binding.getVariable(name) != null ? binding.getVariable(name) : defaultValue
   }
   ```
   
   * **Sampel 1: Modul Bayar (Asuransi / Tagihan)**:
     ```groovy
     String passwordLogin       = getVar('passwordLogin', '<DEV_PASSWORD>')
     String nomorRekeningSumber = getVar('nomorRekeningSumber', '099990000123456')
     String dataDaftarProduk    = getVar('dataDaftarProduk', 'PRUDENTIAL-TOPUP PREMI')
     String dataNomorTagihan    = getVar('dataNomorTagihan', '081200000001')
     String nominalBayar        = getVar('nominalBayar', '100000')
     String dataPin             = getVar('dataPin', '<DEV_MPIN>')
     String tapping             = getVar('tapping', 'Asuransi')
     ```

   * **Sampel 2: Modul Top Up (Pulsa / E-Wallet)**:
     ```groovy
     String passwordLogin       = getVar('passwordLogin', '<DEV_PASSWORD>')
     String nomorRekeningSumber = getVar('nomorRekeningSumber', '099990000123456')
     String inputDataNumber     = getVar('inputDataNumber', '082154117455')
     String customNominal       = getVar('customNominal', '50000')
     String dataPin             = getVar('dataPin', '<DEV_MPIN>')
     String tapping             = getVar('tapping', 'Pulsa')
     ```

6. **Penerusan Variabel Menu ke Child Screen Flow**:
   Master meneruskan variabel bersih tersebut ke Screen Flow anak lewat Map argumen `Mobile.callTestCase`:
   - Navigasi Menu: `'tapping': tapping`
   - Daftar Produk: `'namaProduk': dataDaftarProduk`
   - Nomor Pelanggan: `'nomorPelanggan': dataNomorTagihan` (atau `'inputDataNumber': inputDataNumber` pada Top Up)
   - Detail Konfirmasi: `'nominalBayar': nominalBayar` (atau `'customNominal': customNominal` pada Top Up)
   - Struk Pembayaran: `'biller': dataDaftarProduk`

7. **Doktrin Form Input Bayar Modular 3-Tahap (Anti-Monolithic-Form-Hallucination & Path Veracity Invariant)**:
   - **Form Bayar Bersifat Modular & Dinamis**: Formulir pengisian transaksi Bayar (`01. Detail Pembayaran`) TIDAK PERNAH monolitik. Form tersebut dimodelkan menjadi 3 Screen Flow modular independen yang berurutan sesuai alur render React Native:
     ```groovy
     // 1. Pilih Produk / Biller (Bottom Sheet)
     Mobile.callTestCase(
         findTestCase('Test Cases/Screen Flow/Dashboard Folder/Top Up dan Bayar Folder/Bayar/Kolom Pengisian Bayar/01. Daftar Produk/Asuransi/Pilih Produk'),
         ['namaProduk': dataDaftarProduk, 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
         FailureHandling.STOP_ON_FAILURE
     )

     // 2. Pilih Jenis Produk (OPTIONAL - Hanya jika produk memiliki sub-produk seperti Premi Pertama / Non Premi)
     if (jenisProduk) {
         Mobile.callTestCase(
             findTestCase('Test Cases/Screen Flow/Dashboard Folder/Top Up dan Bayar Folder/Bayar/Kolom Pengisian Bayar/02. Jenis Produk (OPTIONAL)/Asuransi/Pilih Jenis Produk'),
             ['jenisProduk': jenisProduk, 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
             FailureHandling.STOP_ON_FAILURE
         )
     }

     // 3. Input Nomor Pelanggan / Tagihan & Tap Lanjut
     Mobile.callTestCase(
         findTestCase('Test Cases/Screen Flow/Dashboard Folder/Top Up dan Bayar Folder/Bayar/Kolom Pengisian Bayar/03. Nomor Pelanggan atau Cari Favorit/Cari Favorit'),
         ['nomorPelanggan': dataNomorTagihan, 'inputMethod': 'new', 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
         FailureHandling.STOP_ON_FAILURE
     )

     // 4. Konfirmasi Detail Pembayaran
     Map dataKonfirmasi = Mobile.callTestCase(
         findTestCase('Test Cases/Screen Flow/Dashboard Folder/Top Up dan Bayar Folder/Bayar/Kolom Pengisian Bayar/04. Detail Pembayaran/Asuransi/Manulife - Non Unit Link/Detail Pembayaran'),
         ['screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
         FailureHandling.STOP_ON_FAILURE
     )

     // 5. Input MPIN
     Mobile.callTestCase(
         findTestCase('Test Cases/Screen Flow/Halaman MPIN/MPIN'),
         ['dataPin': dataPin, 'screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter],
         FailureHandling.STOP_ON_FAILURE
     )

     // 6. Struk Pembayaran (Otomatis Menjalankan Rekonsiliasi & Tutup Struk ke Dashboard)
     Map dataStruk = Mobile.callTestCase(
         findTestCase('Test Cases/Screen Flow/Dashboard Folder/Top Up dan Bayar Folder/Bayar/Kolom Pengisian Bayar/04. Struk Pembayaran/Asuransi/Manulife - Non Unit Link/Struk Pembayaran'),
         ['screenshotPath': screenshotPath, 'screenshotCounter': screenshotCounter, 'konfirmasiData': dataKonfirmasi],
         FailureHandling.STOP_ON_FAILURE
     )
     ```
   - **Strict Anti-Monolithic-Hallucination Invariant**: DILARANG KERAS mengasumsikan, mengarang, atau memanggil path fiktif monolitik seperti `.../04. Detail Pembayaran/Detail Pembayaran` untuk mengisi formulir! Path tersebut adalah halusinasi AI yang memicu fatal error `java.lang.IllegalArgumentException: Cannot find test case`.
   - **Physical Path Veracity & Anti-Defensive Accountability**: Setiap path `findTestCase('...')` WAJIB divalidasi keberadaan fisik file `.tc` dan skrip pasangannya di disk. Dilarang keras bersikap defensif atau beralasan pasif *"yang fisiknya memang tidak pernah ada!"* seolah-olah sistem yang salah.
   - **Filter First on Searchable Dropdown/Modal Sheets (Anti-Unfiltered-Tap Invariant)**: Setiap kali bottom sheet atau modal pemilihan (seperti `Daftar Produk`, `Pilih Bank`, atau daftar pencarian lainnya) memiliki kolom `EditText` pencarian (`inputCari`), runner WAJIB mengetikkan nama target ke kolom pencarian terlebih dahulu (`Mobile.setText(inputCari, namaProduk)`), menyembunyikan keyboard (`Mobile.hideKeyboard()`), mengambil screenshot filtered list, dan BARU mengetuk item hasil filter tersebut (`Mobile.tap(targetItem)`). DILARANG KERAS langsung men-tap item tanpa melakukan filter pencarian terlebih dahulu!
   - **Mandatory Autonomous Detection & Filling of Confirmation Screen EditTexts (Anti-Empty-Confirmation-Input Invariant)**: Pada layar konfirmasi pembayaran (khususnya Asuransi dan biller yang meminta input nominal bayar, premi, atau referensi), runner WAJIB mendeteksi keberadaan field `EditText` (`inputNominal`) secara otonom di layar (`waitForElementPresent`). Jika elemen tersebut terdeteksi ada di layar, runner WAJIB mengisinya (`Mobile.setText`) dengan nilai `nominalBayar` (atau fallback otomatis dari nilai tagihan / default valid `100000`), menekan ENTER, dan menyembunyikan keyboard, BUKAN membiarkannya kosong atau mensyaratkan variabel `nominalBayar` harus ada nilainya terlebih dahulu sebelum mendeteksi field!

8. **Smart Context-Aware Timeout Recovery & Post-Dismiss Screen State Awareness (Doktrin Boss Yerly)**:
   - Positive Test Case yang mengalami timeout backend staging (kode `99`, `M68`, `F68`, `OA0099`, `40`, `RC99`, dll) WAJIB memanfaatkan `SmartRetryHelper.executeSmartTimeoutRecovery`.
   - Engine otomatis menutup dialog timeout (`OK`/`TUTUP`), menganalisis state layar pasca-dismiss (`detectCurrentScreenState()`):
     * *In-Place Stay*: Jika tetap di layar form/MPIN, re-tap in-place tanpa perlu ulang dari Dashboard (hemat ~30 detik).
     * *Kicked to Dashboard*: Jika mental ke Dashboard, navigasi ulang penuh memanfaatkan Context Memory.
   - Anggaran retry maksimal 1x (`Strict Single-Retry Budget`).
   - Jika percobaan ke-2 tetap timeout, cetak log forensik transparan:
     `// TIMEOUT PADA: [Layar ...] - Code [...] - State Pasca-Dismiss: [...] - Percobaan: 2x (1x Inisial + 1x Smart Retry) - Host Biller Unresponsive di Staging.`
   - Master Test Case tetap 100% Calling-Only murni melalui delegasi closure ke Screen Flow.

---
