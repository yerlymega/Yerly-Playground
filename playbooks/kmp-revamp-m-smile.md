# 📱 Playbook: Bank Mega M-Smile KMP & Revamp Automation Standard — Yerly-Playground 🌸

> **Document ID**: `KB-YERLY-KMP-REVAMP-001`  
> **Status**: `CANONICAL & ACTIVE (P0 CRITICAL)`  
> **Scope**: `Bank-Mega-QA/KMP-Revamp_M-Smile` (Compose Multiplatform / KMP) & `Bank-Mega-QA/Revamp_M-Smile` (React Native)  
> **Companion**: [`qa-katalon-mobile.md`](qa-katalon-mobile.md) · [`locara-self-healing.md`](locara-self-healing.md) · [`datacore-ssot.md`](datacore-ssot.md)

---

## 1. Pergeseran Arsitektur: Revamp (React Native) vs. KMP (Compose Multiplatform)

| Aspek Teknis | `Revamp_M-Smile` (React Native Legacy) | `KMP-Revamp_M-Smile` (Kotlin / Compose Multiplatform) |
|---|---|---|
| **Ukuran APK & Runtime** | ~234.8 MB, Hermes JS bridge, multi-ABI | ~36.9 MB (-84%), native rendering tanpa JS bridge, single DEX |
| **Pohon Visual UI** | Hierarki `ViewGroup` berlapis, rentan collapse di Android 14–16 | Hierarki Compose datar dan deterministik lintas versi Android |
| **Kontrak Locator** | Relative XPath (`/ancestor::`, `/parent::`) + Accessibility ID | Universal `testID` (`testTagsAsResourceId = true` → `@resource-id` di Android & `accessibilityIdentifier` di iOS) |
| **Katalog Produk** | Sebagian berpindah screen/modal terpisah | **Dynamic In-Page Catalog**: muncul di layar yang sama pasca-input nomor |
| **Organisasi Test** | `Test Cases/Master/` + `Test Cases/Screen Flow/` | `Test Cases/Master Test Case/` + `Test Cases/Child Test Case/` (dipisah `Positive/` & `Negative/`) |
| **Self-Healing Engine** | Legacy exception handler | `LocaraHook` (`ENABLE_LOCARA`, profil `KMP` / `REVAMP` / `AUTO`) |

### Kontrak Universal `testID` KMP (`<layar>_<elemen>_<sufiks>`)
- **Sama persis antara Android (`@resource-id`) dan iOS (`Accessibility ID`)**, serta netral lintas bahasa (ID/EN).
- **Aturan Mutlak**: Gunakan `testID` untuk menemukan elemen; gunakan teks **hanya untuk asersi** (`VerificationHelper`).
- **Sufiks Kanonikal**: `_screen`, `_button`, `_input`, `_tap`, `_error`, `_value`, `_title`, `_sheet`, `_scrim`, `_item_<key>`, `_card`, `_back_button`, `_close_button`.
- **Dynamic PIN Pad (`confirm_pin_sheet`)**: Keypad diacak setiap kali sheet dibuka atau PIN salah, namun `pin_key_<digit>` selalu menempel pada **nilai angkanya**, bukan posisi grid. Digit ke-6 memicu **auto-submit** (`pin_processing`) tanpa tombol OK.

---

## 2. Doktrin Dua Pilar Verifikasi (Two-Pillar Verification Invariant)

Untuk menghilangkan penggunaan Groovy raw `assert` yang tidak informatif **tanpa** membuat wrapper boolean palsu (`verifyTrue`/`verifyFalse`):
1. **Pilar 1 — Kesiapan Layar & Navigasi (`WaitUtil`)**:
   Gunakan `WaitUtil.waitForScreen(...)` / `WaitUtil.waitForElementPresent(...)` lalu `if (!isLoaded) KeywordUtil.markFailedAndStop(...)`.
2. **Pilar 2 — Verifikasi Data Transaksi (`helpers.VerificationHelper`)**:
   - `verificationValidationText`: validasi status (`BERHASIL`) dan pesan error.
   - `verificationValidationTextAny`: validasi multi-pola dipisah `|` dengan loop `for` sederhana (ramah QA junior).
   - `verificationMaskedNumber`: rekening sumber ter-masking (`1074****8114`).
   - `verificationMatch`: pencocokan provider, produk, atau inline error form.
   - `verificationNumeric`: nominal, biaya admin, total pembayaran, dan integritas aritmatika (`Nominal + Biaya Admin == Total`, `Header Total == Detail Total`).

---

## 3. Aturan Operasional Baku KMP & Revamp (Rules 53–72)

| Rule | Nama Aturan | Ketentuan Inti |
|---|---|---|
| **Rule 53** | **In-Page Dynamic Catalog** | Dilarang mengetuk `Continue`/`Lanjut` pada child input nomor HP. Katalog paket/denom muncul di layar yang sama; `Continue` hanya diketuk **setelah** item dipilih. |
| **Rule 54** | **3-Stage Balance Pre-Check** | Master transaksional wajib inspeksi saldo awal melalui 2 rute baku: **Rute 1** (Login → Dashboard Saldo Awal → Akun Saya → Detail Tabungan & Hold Balance → Reset Dashboard → Transaksi → Rekonsiliasi Saldo Akhir → `finally` Reset) atau **Rute 2** (langsung shortcut transaksi dari Detail Tabungan tanpa balik ke Dashboard). |
| **Rule 55** | **Object Repository First** | Wajib pakai `findTestObject('Object Repository/...')` untuk elemen yang sudah ada `.rs`-nya. Inline `new TestObject` hanya boleh untuk secondary fallback berparameter dinamis saat runtime. |
| **Rule 56** | **Domain Variable Segregation** | Pisahkan tegas `nominal` (Pulsa) dan `packageName` (Paket Data). Dilarang nesting `getVar` redundant. |
| **Rule 57** | **Master Parameter Hygiene** | Dilarang mengoper konfigurasi infrastruktur (`delayDuration`, `pageLoadDuration`) dari Master ke Child; Child ambil langsung dari `MobileBaseConfig`. Master hanya oper data bisnis dinamis & konteks screenshot (`screenshotPath`, `screenshotCounter`). |
| **Rule 58** | **Static Import Over `CustomKeywords`** | Dilarang memanggil `CustomKeywords.'screens.X.method'(...)`. Wajib static import Groovy (`import screens.DashboardScreen` → `DashboardScreen.method(...)`) demi type safety dan compile-time verification. |
| **Rule 59** | **Anti-Skeleton Shimmer (3-Lapis)** | Jangan screenshot hanya karena `home_screen` muncul (<0.5s saat shimmer). Urutan wajib: (1) `WaitUtil.waitForScreen([PnlHomeScreen], 20)`, (2) tunggu data riil (`TxtCardNumber`/`TxtGreeting`), (3) jeda stabilisasi singkat (`Mobile.delay(2..3)`). |
| **Rule 60** | **Anti-Legacy DOM/XPath Crawling** | Dilarang memakai `/../..`, `/parent::*`, `/following-sibling::*`, `/ancestor::*`, `com.horcrux.svg.SvgView`, atau asumsi `ViewGroup`/`TextView[1]` di KMP. Utamakan `findTestObject(...)`; fallback hanya predicate `@resource-id`. |
| **Rule 61** | **Junior-Friendly Explicit Child TC** | Dilarang membuat Child TC berupa 1-baris black-box wrapper. Langkah inti (`findTestObject`, `tap`, `setText`, `hideKeyboard`, `takeScreenshot`) wajib eksplisit dan berurutan. Pisahkan subfolder `Positive/` dan `Negative/`. |
| **Rule 62** | **100% English Identifiers & Package Boundary** | Class, method, konstanta, dan variabel wajib English bersih. `Keywords/screens/*Screen.groovy` khusus aksi UI per-layar (`100% findTestObject`); `Keywords/helpers/*Helper.groovy` khusus utilitas lintas-modul. |
| **Rule 63** | **Multi-Surface Login & Keyboard Guard** | Login muncul via 3 permukaan: Cold Launch (`lock_screen`), Guest Home (`home_login_button`), atau Modal Sheet (`shell_modal_sheet` + `lock_password_input` tanpa `lock_screen`). Saat keyboard terbuka, `lock_register_button` tersembunyi — wajib `hideKeyboard` sebelum mencarinya. |
| **Rule 64** | **Compose `*_error`, Timing & Android 14+ Overlays** | Node `*_error` berupa `android.view.View` (`text=""`) pembungkus `TextView` anak → baca via `MobileElementUtil.safeGetText(...)`. Validasi awal terjadi **On-Submit**, lalu **Real-Time Re-Validation**. Tangani overlay opsional Android 14+ (`com.google.android.permissioncontroller` dengan curly apostrophe `Don’t allow`, `intentresolver`, `autofill_save_no`) dan universal alert (`*[ends-with(@resource-id, '_alert_message')]`). |
| **Rule 65** | **Per-Screen Numbered OR (Anti-Flat-Dump)** | Dilarang menumpuk puluhan `.rs` dari banyak layar dalam 1 folder flat. Pecah urut per-layar (`01. ...`, `02. ...`, `03. ...`) lengkap dengan `.meta`, pindahkan via `git mv` tanpa mengubah `<locator>`. |
| **Rule 66** | **Anti-Over-Clever Groovy di Child TC** | Dilarang memakai inline closure kompleks, spread-dot (`*.trim()`), atau chaining `.findAll { ... } as String[]` di Child TC. Gunakan `VerificationHelper.verificationValidationTextAny(...)` yang lugas. |
| **Rule 67** | **Infinite Loading Watchdog & Cold-Restart** | Jika `loading_overlay`, `pin_processing`, shimmer, atau `login_timeout_sheet` macet melewati batas (**15–20s** navigasi/katalog; **45–60s** transaksi uji timeout), wajib **force-stop** app → **cold-launch** → **re-login** (Rule 63) → tunggu `home_screen` stabil (Rule 59) → lanjutkan checkpoint (**maks 2x** retry). |
| **Rule 68** | **Deterministic Live Spying State Machine (`S0`–`S7`)** | Dilarang aksi UI buta tanpa verifikasi state. Wajib jalankan gerbang tertutup `S0`–`S7` di bawah ini. |
| **Rule 69** | **`BindingUtil` SSOT, Single-Account SOF Guard & Top Up Quirks** | Wajib memakai `utils.BindingUtil` (`getString`, `getStringAllowEmpty`, `getBoolean`, `getInt`, `getObject`) menggantikan closure lokal `def getVar`/`def getBoolVar` (mencegah `"false" as boolean == true`). Cek 4 digit terakhir `PnlSofSummary` sebelum `switchSourceOfFunds` (skip `BtnSofChange` jika rekening target sudah aktif / sesi 1 rekening). Paket Data `<10` digit wajib memilih tile paket dulu sebelum `Lanjut` agar `seluler_number_error` terpicu; Smartfren `088*` DEV membedakan Paket Data (`ISS-0001` tidak tersedia) vs Pulsa (`7` tile aktif); PLN Prabayar auto-trim maks `15` digit dan menampilkan `[S31]`/`[S33]`/`[S36]` pada `alert_code`. |
| **Rule 70** | **KMP Datacore Google Sheets Sync & Bahasa Indonesia Notes** | Peta kolom aman vs formula terlarang (`DATACORE`: aman `L:O`, `Q`, `V:Z`, `AA:AC`, `AK`; terlarang `A:K`, `P`, `R`, `AD:AF`, `AJ`; `Issue Tracker`: aman `D`, `L:Q`, `W`; terlarang `C`, `E:K`, `S:T`, `V`). Kolom `DATACORE!AK` (`Notes`) wajib 100% Bahasa Indonesia natural format bullet list multi-baris (`- Status Script`, `- Data Uji`, `- Hasil`/`- Kendala`, `- Tindak Lanjut`) tanpa jargon kode/Git/PR/resource-id mentah. Pisahkan `W` (`Issue Desc` hanya untuk defect/blocker nyata) vs `AK`; simpan tanggal ISO `YYYY-MM-DD` lalu salin format (`PASTE_FORMAT`) agar tampilan `DD/MM/YYYY` utuh. |
| **Rule 71** | **Master TC `Dashboard/` Hierarchy & Zero Legacy Hygiene** | Seluruh Master Test Case fitur di bawah Dashboard wajib ditempatkan di `Test Cases/Master Test Case/Dashboard/<Modul>/` + `Scripts/...` (dilarang di root `Master Test Case/`). Migrasi via `git mv` sambil menyinkronkan `<testCaseId>` di `Test Suites/*.ts` (`1-to-1` parity). Setelah suite Datacore lengkap & nol referensi eksternal, hapus bersih TC legacy non-Datacore via `git rm -r`. |
| **Rule 72** | **Anti-OS-Clipboard & Google Sheets Zero-Spillover Gate** | Dilarang mutlak memakai `Meta+c/v/Shift+v` atau `Control+c/v/Shift+v` pada browser automation spreadsheet (di Chrome DevTools macOS, `Meta+c` gagal diam-diam sementara `Meta+Shift+v` menempelkan isi clipboard OS multi-baris ke baris tetangga). Wajib memakai `gsheets` CLI, input langsung di Formula Bar per sel tunggal, atau synthetic JS `DataTransfer` `ClipboardEvent('paste')` yang memverifikasi `t-name-box` tepat sebelum dispatch; wajib audit read-back + screenshot mencakup `±3` baris tetangga (`0` spillover, `0` tanda merah validasi). |

### Protokol Keyboard Bersih (Anti-Double-Back Invariant)
- Dilarang chaining `Mobile.hideKeyboard()` lalu langsung `Mobile.pressBack()` (jika keyboard sudah turun, `pressBack()` melempar runner mundur ke layar sebelumnya).
- Standar baku pasca-setter: `Mobile.hideKeyboard(FailureHandling.OPTIONAL)` + `Mobile.delay(1)` → ambil screenshot evidence (viewport bersih tanpa keyboard) → tap tombol target.
- Pada modal input React Native (Revamp lama), gunakan `Mobile.pressKeyCode('ENTER', FailureHandling.OPTIONAL)` agar event commit form terpicu sebelum tap tombol `Ok`.

---

## 4. State Machine Live Spying Deterministik (Rule 68: `S0`–`S7`)

```text
[S0: Pre-Flight & Focus] -> [S1: Clean Screen Entry] --(Hang)--> [S7: Rule 67 Cold-Restart]
         |
         v
[S2: Atomic Clear + Verify-After-Clear]  (assert digits(field.text) == "" ; fallback: re-enter screen)
         |
         v
[S3: Input Injection + Verify-After-Input] (assert digits(field.text) == target BEFORE hide keyboard)
         |
         v
[S4: Deterministic Keyboard Dismiss] (cek dumpsys input_method mInputShown=true -> ESCAPE/header tap)
         |
         v
[S5: Anti-Stale-UI & Transition Proof] (assert field == target AND katalog/operator/error baru segar)
         |
         v
[S6: No-Progress Circuit Breaker] (jika fingerprint state tak berubah maks 2x -> ABORT & log diff)
```

### Guard Keamanan Live Spying Perbankan
1. **Verify-After-Clear**: Jangan pakai loop `while` shell ad-hoc tanpa cek hasil. Kirim satu panggilan `adb shell input keyevent 123 67 67 ...` lalu dump XML untuk memastikan field kosong; jika gagal, keluar-masuk layar agar Compose me-mount state bersih.
2. **Anti-Lockout M-PIN Mutlak**: Uji salah M-PIN (`999999`) **maksimal 1x** lalu segera tutup sheet (`pin_key_cancel` / `confirm_pin_close_button`). Dilarang memicu 3x lockout!
3. **Zero Paid Transaction Waste**: Saat sekadar memetakan katalog/validasi client, hentikan di `seluler_screen` atau `confirm_screen` tanpa mengirim M-PIN.

---

## 5. Flow Transaksi KMP Terverifikasi & Katalog Response Code (`[RC]`)

### A. Flow Universal Top Up Paket Data (`seluler_screen`, Lintas Operator)
1. `home_menu_09_button` (`Topup & Bayar`) → `topup_bayar_topup_paket_data` → `seluler_screen` (`seluler_tab_1`, cek sumber dana).
2. Input nomor ke `seluler_number_input` *(format LPZ 13-digit `008...` → hapus satu `0` di depan)* → tutup keyboard (anti double-back) → `seluler_operator_name` & katalog dinamis muncul di layar yang sama.
3. Pilih `seluler_tile_<N>` → `seluler_continue_button` → `confirm_screen` → `confirm_continue_button` (tangani `repeat_warning_proceed_button` bila muncul) → `confirm_pin_sheet` (keypad acak).
4. **Permukaan Akhir**:
   - **Positive**: `receipt_screen` (`receipt_close_button` → `home_screen`).
   - **Negative / Host RC**: `confirm_alert_message` (`confirm_alert_ok_button` → `home_screen`).
   - **Timeout 30–60s**: `confirm_status_unknown_sheet` (**DILARANG retry otomatis**; cek status transaksi di **Inbox** & **Mutasi**).

### B. Flow Top Up E-Wallet (3 Layar Terpisah — Rule 65)
- `01. Pilih Provider dan Nomor/` (`ewallet_screen`, `ewallet_number_error`) + `Provider/` (`BtnProviderShopeePay`, `Ovo`, `GoPay`, `Dana`, `LinkAja`, `MMoney`).
- `02. Pilih Nominal/` (`ewallet_amount_screen`, `BtnAmountTile0..6`, `BtnAmountCustomInputTap`).
- `03. Sheet Nominal Kustom/` (`ewallet_amount_sheet`, `ewallet_amount_sheet_error`).

### C. Pola Locator Alert Response Code (`Object Repository/Alert/Response Code/`)
- Pola umum lintas modul: `//*[@resource-id="confirm_alert_message" and contains(@text, "[<RC>]")]` + tombol `Alert/_Alert Object/BtnConfirmAlertOk.rs`.
- RC terverifikasi: `[RCM05]` (Undefined Error), `[RCM06]` (Reversal Reject), `[RCM40]` (Transaksi Tidak Dikenal), `[RCM50]` (Denom Tidak Sesuai), `[RCM68]` & `[RC99]` (Transaksi Timeout).

---

## 6. Standar Penamaan Datacore SSOT KMP & Sanitasi Nama File

- **Master Test Case ID KMP**: `TC{P/N}-{D}-{M}-{S}-{SS}-{NormalizedScenarioName}` (contoh: `TCP-1-1-1-1-KirimViaWhatsApp`; pertahankan `-0-` bila `Sub-Sub ID` bernilai `0`).
- **Test Suite ID KMP**: `TS-{DD}-{MM}-{SS} - {DashMap} - {MainModule} - {SubModule}` (zero-padded 2 digit).
- **Anti-Mass-Rename**: Biarkan Test Case / Test Suite eksisting utuh kecuali diminta eksplisit.
- **Sanitasi Simbol Ilegal OS/Katalon**: Hapus/ubah karakter `/`, `:`, `<`, `>`, `'`, `(`, `)`, `&`, `=`, `.` ke `[A-Za-z0-9_-]` PascalCase saat membuat file `.tc`/`.groovy`/`.ts`/folder bukti, dan simpan ID mentah sheet di `<description>` `.tc`. Selalu cek bentrok nama file sebelum menulis agar tidak menimpa test case lain.

---

## 7. Katalon Ghost OR/TC Triage, MIUI Live-Spying Fallback & Safe-Pull v2

1. **Ghost OR/TC (`modifiedVersion` & Cache Berlapis)**: Jika Object Repository / Test Cases tampak kosong padahal file ada di disk, jalankan `grep modifiedVersion *.prj` terlebih dahulu (app Katalon wajib `>= modifiedVersion` proyek). Saat Katalon **CLOSED** (`ps aux | grep "[K]atalon Studio.app"`), bersihkan berurutan: `<project>/.cache/` lalu `~/.katalon/projects/<UUID>/entityReference.index`.
2. **XML Ghost File & `uuidgen` macOS**: Escape `&` mentah ke `&amp;`, lowercase-kan hasil `uuidgen` macOS untuk `<testCaseGuid>`, dan validasi setiap `.tc`/`.rs`/`.meta` dengan `ET.parse(...)`. Pada macOS TCC, folder di `~/.Trash` tidak bisa disentuh CLI — drag keluar lewat Finder manual.
3. **MIUI `uiautomator dump` Killed Fallback & Accessibility Divergence**: Saat `uiautomator dump` mati `"Killed"`, gunakan server HTTP `io.appium.uiautomator2.server` (`adb forward tcp:6790 tcp:6790`, `POST /session {"capabilities":{}}` tanpa relaunch app → `GET /session/$SID/source`). Ingat urutan XML `text="..."` muncul **sebelum** `resource-id="..."`, dan tombol toggle layar `Atur` wajib diverifikasi dengan **screenshot atomik** (tree aksesibilitas tetap mask `08xxxxxx4353`).
4. **Safe-Pull & Atomic TC Rescue CLI**: Gunakan `python3 tools/katalon_safe_pull.py audit` / `pull --dry-run` (simulasi 3-way worktree + guard Katalon terbuka) dan `rescue <nama_tc>` untuk pemulihan atomik `.groovy` + `.meta` + `.tc`.

---

## 8. Pembelajaran Lapangan KMP & QA Bank Mega (Lockout Recovery, Deep Link, Anti-Clipboard & DataCore Tooling)

1. **`[RC22]` Account Lockout Self-Service Recovery & Post-Recovery Card Reordering**:
   - `[RC22]` mencabut *local device binding* pada perangkat: pasca `am force-stop` & cold relaunch aplikasi mendarat di Guest Home, dan mengetuk menu langsung melempar ke `welcome_screen` (`welcome_sudah_punya_button` → re-registrasi DEV `<DEV_ACCOUNT_NUMBER>` + endpoint reset SMS `<INTERNAL_DEV_SMS_RESET_ENDPOINT>` + `[RC78]` `<DEV_MPIN>` → `lock_screen` `<DEV_PASSWORD>`).
   - **Jebakan Post-Recovery Card Reordering**: setelah re-registrasi & login fresh, urutan kartu `home_card_0` bisa bergeser ke rekening sekunder. Otomasi dilarang mengasumsikan `home_card_0` selalu rekening utama — wajib seleksi dinamis berdasarkan nomor rekening target.
2. **Deep Link Lock-First Routing & Early-Exit Loading Polling (`U-477` / `U-485` / `U-483` / `U-344` / `U-345`)**:
   - Skema deep link KMP (`msmilenew://`, `msmilenewdev://`, `https://deeplinkdev.bankmega.com`) saat belum login membuka `lock_screen`, lalu setelah login **langsung melompat ke layar tujuan** tanpa singgah di `home_screen`. `Child Login.tc` yang mengecek `PnlHomeScreen` akan *false-fail*; wajib gunakan helper khusus `loginOnLockScreenForDeeplink(...)` / `triggerAndLoginViaLock(...)`.
   - Fallback ke `my_account_screen` (`/account/<unowned>`) dapat memicu `loading_overlay` hingga `±30 detik` dari `/api/v1/account-activations` → beri batas tunggu `WaitUtil.waitForScreen([PnlMyAccountScreen], 35)`.
   - **Early-Exit Polling `PnlLoadingOverlay` + Guard `*_failed`**: jangan keluar loop polling memakai `!verifyElementExist(Title)` karena header halaman tetap aktif selama loading berlangsung. Gunakan **`!verifyElementExist(Object Repository/Help/Live Chat/PnlLoadingOverlay)`** setelah memeriksa panel error (`*_failed`), lalu wajib gagal eksplisit (`KeywordUtil.markFailedAndStop`) bila panel error tampil (anti false-green).
   - **Temuan Empiris Layanan `Atur` (`U-344` Ubah M-PIN & `U-345` Ubah Password)**: input M-PIN bersifat numerik murni (`inputType=0x12`, karakter non-angka langsung ditolak client sebagai `Pin tidak valid`), salah M-PIN lama mengembalikan `[RC 02]` dan mengosongkan ketiga kolom setelah OK, sedangkan Ubah M-PIN sukses menjaga status login dan `atur_biometric_switch` tetap aktif. Untuk Ubah Password, selalu audit validasi karakter spesial di client maupun status HTTP backend (`/cgpass`) sebelum menyatakan skenario lolos.
3. **Google Sheets Anti-OS-Clipboard Gate (`Rule 72`) & Proactive Web Form Validation**:
   - Terapkan larangan shortcut clipboard OS (`Rule 72`) dan audit `±3` baris tetangga di setiap otomasi browser spreadsheet.
   - **Proactive Web Form Field Validation**: saat mengisi form QA/tracker web, baca helper text, aturan regex/format, counter, dan warning tepat setelah tiap kolom diisi; adaptasi format non-semantik; lakukan full sweep `0` error merah & `0` warning sebelum submit.
4. **Bank Mega QA Tooling Patterns (`MEGA-SDD` Auth & Multi-Profile DataCore RN vs KMP)**:
   - Integrasi gateway `MEGA-SDD` (NIP + password + OTP opsional) menyimpan token JWT terenkripsi `AES-256-GCM` dengan auto-refresh tanpa menulis password plaintext ke disk; integrasi GitHub memakai `gh auth status` + **Account Org Guard** agar push ke organisasi `Bank-Mega-QA` selalu memakai akun `MuchoRio`.
   - Pemisahan profil DataCore independen (`Revamp React Native`, `Revamp KMP`, dan `DataCore Lokal .xlsx/.csv`) menjaga kompatibilitas pemanggil eksisting sambil memungkinkan komparasi KPI migrasi modul RN vs KMP secara transparan.

