---
name: vibe-test
description: >-
  QA Automation, Katalon Studio, Appium, Playwright, and Test Matrix (P0-P3) generation mode.
  Use when Yerly asks to create test cases, write automation scripts, design verification matrices,
  audit object repositories, or hunt for edge cases and assertion vulnerabilities.
---

# /vibe-test — Enterprise QA Automation & Verification Mode

> **Mode:** Deep Automation Scripting, Mobile Object Repository Governance & Test Engineering  
> **Target Frameworks:** Katalon Studio Groovy 9.x+, Appium 2.x (UiAutomator2 / XCUITest), Playwright  
> **Enterprise Standard:** Bank Mega QA Automation Standard (`Revamp_M-Smile`)  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-test`

---

## 1. Visi & Prinsip Rekayasa Automasi Mutu

Otomasi pengujian bukan sekadar merekam klik mouse (*record and replay*) yang rapuh. 

`/vibe-test` adalah mode rekayasa otomasi pengujian tingkat enterprise yang mengedepankan **Page Object Model (POM), selector berbasis Accessibility ID yang deterministik, penanganan polling dinamis, serta ketahanan tinggi terhadap perubahan layout**.

```
┌─────────────────────────────────────────────────────────────┐
│                    TEST AUTOMATION AXIOM                    │
│  "A locator dependent on index or full hierarchy is debt;   │
│   a semantic Accessibility ID locator is an asset."         │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Invarian Baku Katalon Studio & Mobile QA (Bank Mega Standard)

Setiap script, keyword, dan object repository yang dibuat atau dimodifikasi oleh Yerly wajib mematuhi aturan baku:

### 2.1 KeywordUtil API Invariant (Strict Katalon Invariant)
DILARANG KERAS memanggil method fiktif pada `KeywordUtil` (seperti `KeywordUtil.logWarn(...)` atau `KeywordUtil.logWarning(...)`). Hanya gunakan API resmi:

| Method Resmi | Perilaku & Level Log |
| :--- | :--- |
| `KeywordUtil.logInfo(String message)` | Mencatat informasi jalannya skrip ke console & report |
| `KeywordUtil.markWarning(String message)` | Menandai step sebagai warning tanpa menghentikan test |
| `KeywordUtil.markFailed(String message)` | Menandai step GAGAL dan menghentikan eksekusi jika `STOP_ON_FAILURE` |
| `KeywordUtil.markPassed(String message)` | Menandai verifikasi sukses eksplisit |
| `KeywordUtil.markError(String message)` | Menandai adanya kesalahan sistem/unhandled exception |

### 2.2 AST & Lexical Brace Balance Invariant (`depth == 0`)
Setiap blok kode Groovy wajib memvalidasi integritas kurung kurawal. Jumlah kurung buka `{` harus tepat sama dengan kurung tutup `}` di akhir file (`depth == 0`). Dilarang meninggalkan loop atau try-catch menggantung yang dapat merusak kompilasi Katalon IDE.

### 2.3 Resilient Teardown Protocol
Pada listener `@AfterTestCase` atau helper `AppManager.closeCurrentApp()`, pemanggilan `Mobile.closeApplication()` **WAJIB** menyertakan parameter `FailureHandling.OPTIONAL`:
```groovy
Mobile.closeApplication(FailureHandling.OPTIONAL)
```
Hal ini mencegah timbulnya error fatal *"No driver found"* saat sesi Appium telah ditutup lebih dulu oleh hook test suite.

### 2.4 Standarisasi Object Repository & Anti-Attributes Trap
- **Zero Unsolicited Modification**: Dilarang memodifikasi file `.rs` tanpa instruksi Yerly.
- **Pengecualian Baku Bank Mega**: Setiap elemen tombol aksi atau dialog container `android.view.ViewGroup` yang memiliki `content-desc` (seperti `OK`, `Tutup`, `Lanjut`, `Batal`, `Buka Rekening`) **WAJIB LANGSUNG DIUBAH** dari default `ATTRIBUTES`/`BASIC` ke:
  - `selectorMethod: ACCESSIBILITY`
  - `locatorStrategy: ACCESSIBILITY`
  - `<locator>{content-desc}</locator>`
  - Tag `content-desc` isSelected: `true`

### 2.5 Protokol Eksekusi Prompt Standardisasi Object Repository (Master Prompt Invariant)
Setiap kali diminta memeriksa, membuat, atau menyempurnakan Object Repository di Katalon/Appium:
1. **Prinsip Surgical Changes**: Jangan mengubah file di luar scope, jangan menghapus objek valid, pertahankan konvensi `{StepNumber}. {ComponentType} - {ElementName}.rs` dan deskriptor `.meta`.
2. **Inspect First, Modify Second**: Lakukan `READ` terlebih dahulu sebelum `UPDATE`/`CREATE`. Matikan konflik driver dengan `adb shell am force-stop io.appium.uiautomator2.server` jika dump XML hang.
3. **Doktrin Klasifikasi Fungsional (Zero-Label Fluff Rule)**:
   - Dilarang membuat elemen label statis (`Label Sumber Dana`, `Label Provider`, `Label Nominal`, dsb.).
   - Hanya 4 taksonomi yang diizinkan: **TAPPING** (tombol/switch/dropdown trigger), **IMAGES** (fallback visual), **SETTER** (EditText/input), **GETTER** (assert header/ekstraksi value saldo/nomor).
4. **Dual-Strategy Hierarchy**: Primary = Native Locator (`ACCESSIBILITY`/`XPATH`), Fallback = Appium Images (`Include/images/<name>.png`).
5. **Dynamic Parameterized Locators**: Gunakan `${variable}` untuk list berulang (kontak, nominal, rekening, favorit): `//*[(@class='android.widget.TextView' or @class='android.view.ViewGroup') and (@text='${variable}' or @content-desc='${variable}')]`.
6. **Sub-Hierarchy & Bottom Sheet**: Pisahkan bottom sheet atau layar mandiri ke subfolder bernomor hirarkis dengan file `.meta`.
7. **Format Laporan Wajib 4 Bagian**:
   - `1. Objects inspected`
   - `2. Changes`
   - `3. Verification`
   - `4. Notes`

---

## 3. Matriks Pengujian Kritis P0–P3

```markdown
| Criticality | Cakupan Domain Finansial | Pola Assertion |
| :--- | :--- | :--- |
| **P0 (Critical)** | Autentikasi Login, Transaksi Finansial, BI-FAST, QRIS, Mutasi Saldo | Verifikasi kode resi transaksi, status BERHASIL, pemotongan saldo akurat |
| **P1 (High)** | Validasi Form, Limit Transaksi, Cek Saldo, Error Dialog Parsing | Verifikasi popup error code spesifik (misal: `UM00B4`), blocking submit button |
| **P2 (Medium)** | Offline Mode, Fallback Jaringan, Boundary Karakter Input, Filter Riwayat | Verifikasi pesan offline, sanitasi input karakter aneh, pagination list |
| **P3 (Low)** | UI Layout Alignment, Kontras Warna Tombol, Penulisan Label Wording | Pemeriksaan visual font size, padding touch target, konsistensi icon |
```

---

## 4. Pola Canonical Script Groovy & Screen Object (POM)

### 4.1 Canonical Screen Object (`Keywords/com/bankmega/screens/TransferScreen.groovy`)
```groovy
package com.bankmega.screens

import com.kms.katalon.core.annotation.Keyword
import com.kms.katalon.core.util.KeywordUtil
import com.kms.katalon.core.model.FailureHandling
import com.kms.katalon.core.testobject.ObjectRepository as findTestObject
import com.kms.katalon.core.mobile.keyword.MobileBuiltInKeywords as Mobile

class TransferScreen {

    @Keyword
    def static void inputNominalTransfer(String amount, int timeout = 10) {
        KeywordUtil.logInfo("[TransferScreen] Memasukkan nominal transfer: ${amount}")
        def inputObject = findTestObject('Object Repository/Transfer/input_Nominal')
        Mobile.waitForElementPresent(inputObject, timeout, FailureHandling.STOP_ON_FAILURE)
        Mobile.setText(inputObject, amount, timeout)
    }

    @Keyword
    def static void tapTombolLanjut(int timeout = 10) {
        KeywordUtil.logInfo("[TransferScreen] Menekan tombol Lanjut")
        def btnLanjut = findTestObject('Object Repository/Transfer/btn_Lanjut')
        Mobile.waitForElementPresent(btnLanjut, timeout, FailureHandling.STOP_ON_FAILURE)
        Mobile.tap(btnLanjut, timeout)
    }

    @Keyword
    def static boolean verifyErrorSaldoKurang(int timeout = 5) {
        def errorDialog = findTestObject('Object Repository/Common/dialog_SaldoKurang')
        if (Mobile.waitForElementPresent(errorDialog, timeout, FailureHandling.OPTIONAL)) {
            KeywordUtil.logInfo("[TransferScreen] Dialog saldo kurang berhasil terverifikasi.")
            return true
        }
        KeywordUtil.markWarning("[TransferScreen] Dialog saldo kurang tidak muncul dalam batas waktu.")
        return false
    }
}
```

### 4.2 Canonical Test Case Script (`Scripts/Transfer/TC_Transfer_BIFAST/Script...groovy`)
```groovy
import com.kms.katalon.core.mobile.keyword.MobileBuiltInKeywords as Mobile
import com.kms.katalon.core.util.KeywordUtil
import com.bankmega.screens.TransferScreen
import com.bankmega.screens.AuthScreen
import com.kms.katalon.core.model.FailureHandling

KeywordUtil.logInfo("=== START SCENARIO: TC_Transfer_BIFAST ===")

try {
    AuthScreen.ensureLoggedIn()
    TransferScreen.inputNominalTransfer(v_amount)
    TransferScreen.tapTombolLanjut()
    
    KeywordUtil.markPassed("Transfer BI-FAST berhasil diajukan dengan nominal: ${v_amount}")
} catch (Exception e) {
    KeywordUtil.markFailed("Eksekusi skenario gagal: ${e.message}")
} finally {
    KeywordUtil.logInfo("=== END SCENARIO: TC_Transfer_BIFAST ===")
}
```

---

## 5. Mandatory Spying Handover Protocol

Saat Yerly selesai melakukan spying Object Repository (`aku udah spying object repository...`):
1. **Audit Total**: Jalankan `git status` dan file search secara menyeluruh. Dilarang hanya mengecek 1 file acak (*anti-tunnel-vision*).
2. **Standardisasi Seluruh Objek**: Ubah seluruh `android.view.ViewGroup` bertombol/dialog ke `selectorMethod: ACCESSIBILITY`. Format nama folder kanonikal `<KODE> - <DESKRIPSI>`.
3. **Strict Raw Spy Purge**: WAJIB LANGSUNG HAPUS seluruh file mentah bawaan spy (`android.view.ViewGroup.rs`, `android.widget.TextView - ...rs`) tanpa sisa! Dilarang menyisakan file mentah di folder OR.
4. **Daftarkan ke Screen Class / Registry**: Tambahkan accessor method baru pada Screen Class terkait atau daftarkan ke `getErrorList()` pada `ErrorScreen.groovy`.
5. **Laporkan Rekapitulasi Lengkap**: Tampilkan daftar seluruh file `.rs` kanonikal yang berhasil distandarisasi ke Yerly secara transparan.

---

## 6. Checklist Delivery /vibe-test

```markdown
[ ] Seluruh script Groovy memiliki file companion .groovy.meta.
[ ] Invarian kurawal (depth == 0) terverifikasi seimbang dari awal hingga akhir.
[ ] KeywordUtil hanya menggunakan method resmi (logInfo, markWarning, markFailed, markPassed, markError).
[ ] Object Repository bertombol terstandarisasi ke Accessibility ID.
[ ] Teardown menggunakan FailureHandling.OPTIONAL pada Mobile.closeApplication().
```

---
*Enterprise QA Autonomous Assurance — Yerly*
