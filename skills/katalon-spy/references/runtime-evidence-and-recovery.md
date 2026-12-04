# Katalon Spy Reference: Runtime Evidence, Error Gates & AIO Architecture

> Bagian dari [`/katalon-spy`](../SKILL.md) — Langkah 6.

### 6. Langkah 6: Verifikasi Runtime & 2-Digit Screenshot Evidence
1. **Format Bukti UAT**:
   - Nama file wajib 2-digit murni: `01.png`, `02.png`, dst.
   - Menggunakan:
     `Mobile.takeScreenshot(screenshotPath + String.format('%02d.png', screenshotCounter.getAndIncrement()))`
2. **Doktrin Kualitas Evidence UAT (Anti-Duplicate & Zero-Transient-Loading)**:
   - **Zero-Keyboard Viewport (The Golden Triad)**: Dilarang keras mengambil screenshot saat soft keyboard menutupi viewport (seperti saat input password login). Terapkan *The Golden Triad*: `Mobile.hideKeyboard()`, tap container/header netral di luar keyboard, atau `pressKeyCode('ENTER')`, dan beri buffer jeda animasi `Mobile.delay(1)` sebelum screenshot.
   - **Zero-Duplicate State Capture**: Dilarang mengambil screenshot berulang pada layar yang sama tanpa perubahan visual (misal: Dashboard dobel di Login & Dashboard, Top Up & Bayar dobel sebelum/sesudah pindah tab, atau layar Konfirmasi Pembayaran dobel sebelum tap Bayar).
   - **Anti-Dimmed & Anti-Skeleton Loading Capture**: Pada layar akun (`Detail Tabungan`) maupun dashboard, screenshot WAJIB diambil SETELAH elemen data akun (nomor rekening dan nominal saldo `Rp`) selesai diekstrak dan dirender sempurna oleh keyword `DetailSavingBalanceScreen`.
   - **Mandatory Form Unmasking on State 3**: Pada form pengisian transaksi (`01. Detail Pembayaran`), saat formulir berada pada State 3: Fully Populated (seluruh kolom produk, jenis, dan tagihan terisi lengkap), runner WAJIB mengetuk toggle icon mata saldo (`01. ViewGroup - Toggle Mata Saldo`) di Card Sumber Dana atas sebelum menjepret screenshot State 3 (`18.png`), sehingga saldo rekening sumber unmasked dan terlihat jelas di bukti UAT.
   - **Anti-Transient Loading Spinner on MPIN**: Pada custom keypad MPIN, pengetukan digit terakhir (digit ke-6) secara otomatis memicu submission transaksi ke backend M-Smile. DILARANG KERAS menjepret screenshot pasca-tap digit terakhir MPIN agar kamera tidak menangkap transient loading spinner (`28.png`). Jepretan MPIN dibatasi pada digit 1 s/d (N-1), dan jepretan selanjutnya langsung ke layar Struk Pembayaran Sukses.
3. **Timing Bukti**:
   - Ambil screenshot data terisi SEBELUM menekan tombol aksi berikutnya.
4. **Penanganan Error Dialog & Backend Restriction Gate**:
   - Jika transaksi menghasilkan alert/error backend berkode (misal `OA0002`, `F68`, `M68`), tangkap via `ErrorScreen.handleErrorDialog` secara elegan.
   - **Generic Backend Restriction (The "Fitur Sementara Tidak Dapat Diakses" Protocol)**: Jika muncul pop-up peringatan tanpa kode error (seperti *"Mohon maaf, untuk sementara fitur ini tidak dapat diakses."* pada environment DEV):
     * Wajib distandarisasikan ke `Object Repository/ERROR SCREEN/Fitur Sementara Tidak Dapat Diakses/` (`00. TextView...`, `01. Button - Ok.rs`, `.meta`).
     * Disediakan handler dismiss non-blocking (`handleFiturTidakDapatDiakses`) yang mengambil screenshot bukti, men-tap `Ok`, dan mengeksekusi teardown `ResetToDashboardUtil.resetToDashboard()` di blok `finally`.
5. **Datacore SSOT Realignment & Cascade Offset Recovery Protocol**:
   - Jika ditemukan pergeseran nomor massal pada test case (cascade offset), wajib merekonsiliasi dengan `datacore_cache.csv` / Datacore SSOT resmi.
   - Lakukan rename atomik berpasangan (`.tc`, folder `Scripts/`, `.groovy`, `.groovy.meta`, dan tag XML internal `<name>`) via direktori staging sementara.
6. **React Native Mobile Form Dynamic Lifecycle Protocol**:
   - **Keyboard Viewport Compression**: Sembunyikan keyboard (`Mobile.hideKeyboard()`) sebelum men-tap elemen form bagian bawah (checkbox SnK, tombol submit).
   - **Modal SnK Mandatory Agreement**: Checkbox persetujuan di React Native disetujui secara sah via modal Syarat & Ketentuan (`Scroll to bottom` -> `Setuju & Lanjutkan`).
   - **Dynamic Inline Error Capture**: Tangkap validasi batas field inline (seperti *"Hanya bisa diisi maksimum 30 karakter!"*) ke dalam OR dan asersi negative test case.
7. **Universal Negative Test Case Lifecycle & 4-Tier Stop-Point Barrier Protocol**:
   - **Benteng 1 (Inline Error / Teks Merah)**: Input teks melebihi limit / simbol -> Sembunyikan keyboard -> Asersi teks merah terdeteksi -> Ambil screenshot -> **LANGSUNG STOP (RETURN)**! Dilarang mengisi field di bawahnya atau mencoba submit.
   - **Benteng 2 (Form Blocker / Dialog Alert)**: Kondisi mandatory dikosongkan (misal SnK / Sumber Dana dilewati) -> Tap tombol submit -> Asersi dialog alert -> Screenshot -> Tap OK Dialog -> **STOP (RETURN)**!
   - **Benteng 3 (Credential Gate / Dialog M-PIN)**: Form lengkap -> Buka layar M-PIN -> Input PIN salah -> Asersi dialog M-PIN salah -> Screenshot -> Dismiss -> **STOP (RETURN)**!
   - **Benteng 4 (Backend Gate / Error Screen)**: Transaksi submit sukses -> Backend menolak -> Asersi Error Screen / Modal -> Screenshot -> Dismiss -> Safe Teardown.
8. **True All-In-One (AIO) Domain Architecture & Dynamic OR Parameterization Protocol**:
   - **Anti-Pseudo-AIO Facade**: Dilarang membuat class Helper berlabel "AIO" yang men-hardcode salah satu varian modul dan memasang parameter palsu (`zakuType = TYPE_ARISAN`). Method bersama (`navigasiMulaiZaku`, `pilihEmojiUniversal`, `setujuiSyaratDanKetentuan`) wajib meroute alur dan path OR secara dinamis berdasarkan varian. Method khusus varian wajib dinamai secara eksplisit tanpa parameter palsu (`arisanAturSumberDana`, `menabungAturTarget`, `pengeluaranSubmitForm`).
   - **Dynamic OR Parameterization Invariant**: Dilarang membiarkan file `.rs` dinamis berisi string kosong `''`. Seluruh elemen dinamis wajib memiliki token variabel resmi (`${emoji}`, `${tanggal}`, `${hari}`, `${nomorRekening}`, `${index}`). Dilarang membuat workaround raw `new TestObject(...)` di Groovy untuk mengakali `.rs` yang rusak.
   - **SOM Completeness**: Screen Class (`screens/ZakuScreen.groovy`) wajib menyediakan SOM getters lengkap untuk seluruh varian modul (Arisan, Menabung, Pengeluaran).

---
