# 🏷️ Playbook: Datacore SSOT Standard & Naming Conventions — Yerly-Playground 🌸

Pedoman standardisasi penamaan skenario dan entitas pengujian merujuk pada Single Source of Truth (SSOT) Google Spreadsheet Datacore Bank Mega.

---

## 1. Rumus Penamaan Kanonikal Master TC

$$\text{TC-}\{\text{P/N}\}\{\text{No}\}\_\{\text{MAINMOD}\}\_\{\text{SUBMOD}\}\_\{\text{SUBSUBMOD}\}\_\{\text{ScenarioName}\}$$

### Contoh Baku:
- `TC-P01_TRANSFER_BIFAST_INQUIRY_NominalNormal`
- `TC-N12_TRANSFER_ONLINE_INPUTNOMINAL_MelebihiLimitHarian`
- `TC-P89_ZAKU_ZAKUARISAN_KLIKICONPENGZAKU_GantiSumberDanaAutodebet-Normal`

---

## 2. Invarian Truncation Immunity

Token resmi dari Datacore yang terpotong (misal: `PULSAREGULETELK`, `LISTRI`, `PINJAM`) **DILARANG** diubah atau dikoreksi ejaannya secara sepihak. Token tersebut adalah identifier baku sistem perbankan.

---

## 3. Standar Sinkronisasi KMP Datacore Google Sheets (Rule 70 & Rule 72)

Saat menyinkronkan progres spying, status TC, dummy data, atau temuan defect ke workbook SSOT KMP (`<KMP_DATACORE_SHEET_ID>`):

1. **Kolom Aman vs Kolom Formula Terlarang**:
   - **`DATACORE`**: aman ditulis `L:O` (PIC, Script Ver., Start/Finish Date), `Q` (`STATUS`), `V:Z` (Issue Date/Desc/Severity/PIC/ETA), `AA:AC`, dan `AK` (`Notes`). **TERLARANG (FORMULA)**: `A:K`, `P` (`Aging`), `R` (`SLA KPI`), `S`, `AD:AF` (`Overall Status`/`Suite Status`), dan `AJ`.
   - **`Data Testing Matrix`**: aman `L` & `N`; **`Issue Tracker`**: aman `D`, `L:Q`, `W` (formula terlarang: `C`, `E:K`, `S:T`, `V`). Pisahkan `1` tiket per sub-produk bila `Test Case ID` berbeda agar `COUNTIFS` sinkron presisi.
2. **Standar `Notes` (`DATACORE!AK`) & Pemisahan `W` (`Issue Desc`)**:
   - Wajib **100% Bahasa Indonesia natural** format bullet multi-baris (`- Status Script: ...`, `- Data Uji: ...`, `- Hasil: ...` / `- Kendala: ...`, `- Tindak Lanjut: ...`) tanpa jargon kode, Git, PR, atau `resource-id` mentah.
   - `W` (`Issue Desc`) hanya diisi untuk defect/blocker nyata; catatan progres/`On Hold` non-defect cukup di `AK` (`Notes`).
   - Simpan tanggal berformat ISO `"YYYY-MM-DD"` dan salin format tampilan (`PASTE_FORMAT`) dari baris berdekatan agar tetap `DD/MM/YYYY`.
3. **Rule 72 — Anti-OS-Clipboard & Audit `±3` Baris**:
   - Dilarang mutlak memakai `Meta+c/v/Shift+v` atau `Control+c/v/Shift+v` pada browser spreadsheet. Gunakan `gsheets` CLI, input langsung Formula Bar per sel tunggal, atau synthetic `DataTransfer` `ClipboardEvent('paste')` setelah memastikan `t-name-box` tepat; verifikasi read-back & screenshot `±3` baris tetangga (`0` spillover, `0` tanda merah validasi).

---
*Datacore SSOT Playbook — Yerly-Playground 🌸*
