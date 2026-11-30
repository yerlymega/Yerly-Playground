---
name: vibe-fix-data
description: >-
  Data Integrity, Schema & Dataset Repair Mode.
  Use when Yerly reports corrupt test data, Excel spreadsheet formula/formatting errors,
  JSON fixture drift, database seed issues, or PII masking leaks.
---

# /vibe-fix-data — Data Integrity, Schema & Dataset Repair Mode

> **Mode:** Test Dataset Medic, Excel Spreadsheet Healer & Schema Drift Repair  
> **Target Formats:** Microsoft Excel (`.xlsx`), JSON Fixtures, Katalon `.dat`, SQL Seeds  
> **Enterprise Standard:** Bank Mega Data Governance Standard / OpenPyXL Engine  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-fix-data`

---

## 1. Visi & Filosofi Pemulihan Integritas Data (Data Soundness)

Dalam pengujian automasi, data uji yang korup atau rumus spreadsheet yang rusak (*#REF! / #VALUE!*) berakibat fatal pada keabsahan hasil pengujian dan laporan audit eksekutif.

`/vibe-fix-data` memulihkan integritas data dengan **merekonstruksi formula Excel dinamis yang patah, membetulkan dropdown validasi native, menyelaraskan schema JSON fixture, dan mensterilkan kebocoran data sensitif**.

```
┌─────────────────────────────────────────────────────────────┐
│                     DATA MEDIC AXIOM                        │
│  "Corrupt test data yields meaningless assertions. Excel    │
│   formulas must evaluate dynamically without hardcoded text"│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Katalog Kerusakan Data & Protokol Rekonstruksi

| Format Data | Kerusakan yang Terjadi | Tindakan Pemulihan Yerly |
| :--- | :--- | :--- |
| **Excel (.xlsx)** | Formula `#REF!`, `#VALUE!`, `#NAME?` pada Sheet Ringkasan | Bangun ulang formula dinamis `=COUNTIF(...)`, `=COUNTA(...)`, `=SUM(...)`. |
| **Excel (.xlsx)** | Dropdown status hilang atau tidak bisa diklik | Pasang ulang DataValidation native OpenPyXL (`Pending,Pass,Fail,Blocked`). |
| **Katalon (.dat)** | Path `<excelSourceUrl>` salah atau sheet name beda | Sinkronkan file deskriptor XML dengan lokasi fisik file `.xlsx`. |
| **JSON Fixture** | Schema drift (field baru belum terdaftar di fixture) | Perbarui mock JSON agar sesuai dengan interface TypeScript / DTO terbaru. |
| **Data Uji PII** | Nomor rekening atau NIK nasabah asli tidak sengaja tertulis | Ganti seketika dengan format mock baku (`99000000001..`, `3171010190******`). |

---

## 3. Rekonstruksi Formula Dinamis Lembar Kerja Excel (Canonical Standard)

Jika ringkasan Test Coverage di Sheet 2 rusak:

```python
# Formula dinamis resmi Bank Mega UAT Test Script Workbook
summary_sheet["B5"] = "=COUNTA('UAT Test Script'!A2:A500)"
summary_sheet["B6"] = "=COUNTIF('UAT Test Script'!D2:D500, \"Positive\")"
summary_sheet["B7"] = "=COUNTIF('UAT Test Script'!D2:D500, \"Negative\")"
summary_sheet["B8"] = "=COUNTIF('UAT Test Script'!H2:H500, \"Pass\")"
summary_sheet["B9"] = "=COUNTIF('UAT Test Script'!H2:H500, \"Fail\")"
summary_sheet["B10"] = "=COUNTIF('UAT Test Script'!H2:H500, \"Blocked\")"
summary_sheet["B11"] = "=COUNTIF('UAT Test Script'!H2:H500, \"Pending\")"
```

---

## 4. Alur Kerja Pemulihan Data

```mermaid
flowchart TD
    DATA_ERR["Laporan Data Korup / Formula Rusak"] --> INSP["1. Inspeksi Berkas (OpenPyXL / JSON Parser)"]
    INSP --> DIAG["2. Diagnosa Sumber Kerusakan (Formula, Syntax, Path)"]
    DIAG --> HEAL["3. Terapkan Rekonstruksi Data / Formula / Dropdown"]
    HEAL --> VAL["4. Validasi Ulang Pembacaan File (Zero Parsing Error)"]
    VAL --> DONE["✅ Data Pulih & Siap Digunakan untuk UAT / Automasi"]
```

---

## 5. Checklist Delivery /vibe-fix-data

```markdown
[ ] Seluruh formula Excel terverifikasi bebas dari error #REF!, #VALUE!, atau #NAME?.
[ ] Dropdown data validation berfungsi mulus di Microsoft Excel.
[ ] Format PII sintetis mematuhi aturan zero production leakage Bank Mega.
[ ] File deskriptor Katalon (.dat) tertaut sempurna ke file sumber.
[ ] Seluruh data fixture JSON tervalidasi terhadap schema data terkini.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*
