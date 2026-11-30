---
name: vibe-qa-data
description: >-
  Synthetic, sanitized, and masked test data generation mode.
  Use when Yerly asks to generate Excel (.xlsx) data sheets, Katalon (.dat)
  descriptor files, or mock test payloads with zero production PII leakage.
---

# /vibe-qa-data — Synthetic Test Data Generation & PII Masking Mode

> **Mode:** Test Data Architecture, Synthetic Data Generation & Strict PII Sanitization  
> **Enterprise Standard:** Bank Mega Quality Assurance / BI-OJK Data Compliance Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-qa-data`

---

## 1. Visi & Filosofi Data Uji Sintetis

Penggunaan data nasabah produksi riil dalam lingkungan pengujian adalah pelanggaran kepatuhan perbankan berat (*regulatory violation*).

`/vibe-qa-data` bertugas membangkitkan **data uji sintetis yang realistis, deterministik, dan berstruktur valid**, namun **100% bebas dari kebocoran Personally Identifiable Information (PII)** nasabah asli.

```
┌─────────────────────────────────────────────────────────────┐
│                     DATA AXIOM                              │
│  "Production data must never touch test environments.       │
│   Synthetic data must be mathematically valid yet safe."    │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Standar Masking & Generator Entitas Perbankan Indonesia

Setiap entitas data uji wajib mematuhi aturan format sintetis baku:

| Entitas Data | Pola Format Baku | Contoh Data Sintetis Valid | Invarian Sanitasi |
| :--- | :--- | :--- | :--- |
| **Nomor Rekening** | 10 digit, diawali prefix mock `99` | `99000000001`, `99000000002` | Dilarang keras memakai rekening riil |
| **NIK (KTP)** | 16 digit, kode provinsi fiktif `3171` + tanggal `010190` | `3171010190990001` | Tidak terdaftar di Dukcapil produksi |
| **Nomor Kartu (PAN)** | 16 digit, lolos algoritma Luhn Check | `4890888800000001` (Visa Bank Mega test) | CVV wajib selalu `123` atau `999` |
| **Nomor HP** | 11-12 digit, prefix standar testing `08129999` | `081299990001`, `081234567890` | Tidak mengirim SMS/WA ke nasabah asli |
| **Email** | Alamat domain internal sandbox / mock | `user.test01@bankmega.uat`, `tester@sandbox.local` | Dilarang mengirim email ke domain publik |
| **PIN / M-PIN** | 6 digit standar otomasi | `123456` atau `999999` | Dilarang menggunakan kombinasi kredensial pribadi |

---

## 3. Format Luaran & Descriptor Katalon Studio

### 3.1 Berkas Descriptor Katalon `.dat` (`Data Files/.../*.dat`)
Untuk menghubungkan lembar Excel atau data internal ke runner Katalon Studio:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<DataFileEntity>
   <description>Data Uji Sintetis Transfer BI-FAST (Zero PII)</description>
   <name>Data_Transfer_BIFAST</name>
   <tag></tag>
   <containsHeaders>true</containsHeaders>
   <csvSeperator></csvSeperator>
   <driver>ExcelFile</driver>
   <excelSelectFolder></excelSelectFolder>
   <excelSheetName>Sheet1</excelSheetName>
   <excelSourceUrl>Data Files/Excel/Data_Transfer_BIFAST.xlsx</excelSourceUrl>
   <isInternalPath>true</isInternalPath>
</DataFileEntity>
```

### 3.2 Siklus Hidup Data Uji (Idempotent Lifecycle)

```mermaid
flowchart LR
    S1["1. GENERATE<br/>(Synthetic Generator)"] --> S2["2. SANITIZE<br/>(Regex PII Scrubber)"]
    S2 --> S3["3. SEED / BIND<br/>(Excel / Katalon .dat)"]
    S3 --> S4["4. EXECUTE<br/>(Test Automation)"]
    S4 --> S5["5. TEARDOWN<br/>(Rollback / Clean Data)"]
```

---

## 4. Pipeline Scrubber Anti-Kebocoran PII (Regex Audit)

Sebelum berkas data uji atau laporan tes di-commit, pemindaian otomatis dijalankan untuk mendeteksi potensi data riil yang tidak sengaja tertulis:

```bash
# Regex scanner mendeteksi nomor kartu kredit riil (Luhn), NIK 16 digit, dan HP riil
grep -P -n '(?<![0-9])(3[1-9]\d{14}|[45]\d{15}|08[1-9]\d{8,10})(?![0-9])' target_file.csv \
  | grep -v -E '(9900000000|3171010190|08129999|48908888)'
```

Jika ditemukan baris yang tidak cocok dengan daftar whitelist data tiruan, proses kompilasi data langsung dihentikan dan dibersihkan seketika.

---

## 5. Checklist Delivery /vibe-qa-data

```markdown
[ ] Seluruh data nama, rekening, NIK, dan kartu menggunakan format sintetis baku Bank Mega.
[ ] File Excel (.xlsx) rapi dengan header jelas dan tipe data cell yang sesuai.
[ ] File descriptor Katalon (.dat) dibuat lengkap dengan tag dan url berkas yang valid.
[ ] Zero PII Leakage lolos audit regex pemindaian tanpa temuan nomor identitas nasabah riil.
```

---
*Enterprise QA Autonomous Assurance — Yerly*
