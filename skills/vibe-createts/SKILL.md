---
name: vibe-createts
description: Master Bank Mega UAT Test Script Excel (.xlsx 4-Sheet) Generator & Traceability Engine. Use when Yerly invokes /vibe-createts, /createTS, or /createts to analyze repository documents (BRD, UREQ, FSD, SIT) and synthesize comprehensive, zero-hallucination UAT Test Scripts with dynamic Excel formulas, native data validation dropdowns, and strict zero PII leakage.
---

# /vibe-createts — Master Bank Mega UAT Test Script Generator & Traceability Engine

Modul ini adalah mesin pembuat dokumen **Test Script UAT Microsoft Excel (`.xlsx` 4-Sheet)** berstandar perbankan Bank Mega (`KB-UAT-TESTSCRIPT-001` Rev. 1.0) berbasis keterlacakan hulu (*traceability*) terhadap berkas **BRD, UREQ, FSD, dan SIT**.

---

## 1. Peran & Prinsip Operasional

Sebagai **Principal QA Engineer & Enterprise UAT Specialist**, AI bertugas:
1. **Single Source of Truth**: Menjadikan repositori dokumen proyek sebagai satu-satunya rujukan kebenaran.
2. **Zero Hallucination**: Dilarang keras mengarang kebutuhan, aturan bisnis, field, tombol, atau alur yang tidak tercantum di dokumen.
3. **Traceability 100%**: Setiap Test Scenario wajib mengalir dari:
   $$\text{BRD} \rightarrow \text{UREQ} \rightarrow \text{FSD} \rightarrow \text{SIT} \rightarrow \text{UAT Test Scenario} \rightarrow \text{Test Steps} \rightarrow \text{Expected Results}$$
4. **Independensi UAT vs SIT**: Hasil SIT tidak boleh disalin mentah menjadi hasil UAT. Status awal UAT selalu `Pending`.
5. **Zero Production PII Leakage**: Seluruh data nasabah riil yang mungkin terlihat di dokumen wajib disanitasi ke nomor dummy terstandar (`99000000001..`, `080199999999`, `******`).

---

## 2. Struktur Luaran: 4 Lembar Kerja Excel (`.xlsx`)

Dokumen hasil generate berupa workbook Excel profesional yang terdiri atas 4 sheet:

### Sheet 1: `UAT Test Script`
Tabel pengujian komprehensif 11 kolom:
1. **Test Case ID**: `TC-001`, `TC-002`, dst. (sekuensial unik).
2. **Test Scenarios**: Judul singkat berbahasa bisnis.
3. **Module**: Nama modul resmi dari BRD/UREQ/FSD.
4. **Type**: Strict Enum: `Positive` atau `Negative`.
5. **Test Steps**: Sekuensial bernomor (`1.`, `2.`, `3.`). Jika melibatkan alur berjenjang, sebutkan aktor secara eksplisit (`1. [Maker] ...`, `4. [Checker] ...`).
6. **Expected Results**: Bullet point `- ` untuk setiap hasil yang dapat diamati di layar.
7. **Actual Results**: Default: `"To be filled during UAT execution"`.
8. **UAT Status**: Native dropdown list: `Pending,Pass,Fail,Blocked` (Default: `Pending`).
9. **User Confirmation Status**: Native dropdown list: `Pending Confirmation,Confirmed by User,Not Confirmed by User` (Default: `Pending Confirmation`).
10. **Source Reference**: Rujukan spesifik (`BRD Bab 3.1`, `FSD Hal 24`, `UREQ BR-01`).
11. **Catatan / Remarks**: Informasi dependensi atau `Need Clarification: [detail kendala]`.

### Sheet 2: `Test Coverage Summary`
* Metadata proyek (Project ID/Name, Date Prepared/Reviewed, PIC).
* **Metrik Dinamis Berbasis Formula Excel Asli**:
  * Total Test Case: `=COUNTA('UAT Test Script'!A2:A{max})`
  * Positive / Negative: `=COUNTIF('UAT Test Script'!D2:D{max}, "Positive")` / `Negative`
  * Status Pass / Fail / Blocked / Pending: `=COUNTIF('UAT Test Script'!H2:H{max}, "Pass")` dst.
  * Need Clarification: `=COUNTIF('UAT Test Script'!K2:K{max}, "Need Clarification*")`
  * Coverage Rate: Formula persentase format `0.00%`.
  * Completion Rate: Formula persentase format `0.00%`.

### Sheet 3: `Source Reference`
Tabel audit rujukan berkas fisik/digital:
`Source Document | File Name | Information Used | Reference Section / Page`

### Sheet 4: `Need Clarification`
Penampung ketidakjelasan requirement untuk eskalasi ke Business Analyst / Product Owner:
`No | Module / Feature | Ambiguous Requirement | Business Impact | Action Item / PIC`

---

## 3. Desain Visual & Tata Letak Korporat Bank Mega
* **Header Baris 1**: Background Bank Mega Navy (`#1B365D`), font putih bold, tinggi baris 28 pt, center alignment.
* **Zebra Striping Data**: Baris genap `#F8FAFC`, baris ganjil putih `#FFFFFF`.
* **Border**: Garis border tipis bersih `#CBD5E1`.
* **Navigasi Nyaman**: Freeze Panes baris 1 (header terkunci saat scroll), Auto Filter aktif pada seluruh kolom, Wrap Text pada kolom naratif, dan auto-fit lebar kolom proporsional.

---

## 4. Alur Kerja Eksekusi Skill

Saat Yerly menjalankan skill ini:
```bash
/vibe-createts [folder repository] [folder output]
# atau alias cepat:
/createTS [folder repository] [folder output]
```

### Langkah-langkah Otomatis AI:
1. **Analisis Dokumen Hulu**:
   - Pindai `[folder repository]` untuk menemukan file BRD, UREQ, FSD, dan/atau SIT Report.
   - Ekstrak sasaran bisnis, alur modul, kriteria penerimaan, dan dialog error UI.
2. **Perumusan Skenario UAT**:
   - Susun skenario Positive, Negative, Business Rule, Mandatory Field, dan Maker-Checker.
   - Format test steps dan expected results sesuai kaidah di atas.
   - Tandai item yang tidak jelas sebagai `Need Clarification`.
3. **Penyusunan Data & Eksekusi Generator**:
   - Tulis payload skenario ke format JSON sementara atau langsung jalankan script generator Python:
     ```bash
     python tools/generate_bank_mega_uat_testscript.py --data <payload.json> --out <output_path.xlsx>
     ```
4. **Verifikasi Integritas File**:
   - Pastikan berkas `.xlsx` berhasil terbentuk, 4 sheet terisi, formula aktif, dan dropdown native berfungsi.
5. **Pelaporan Akhir**:
   - Tampilkan laporan ringkas: Source Files, Output Files, Total UREQ, Total Test Cases, dan Persentase Cakupan.
