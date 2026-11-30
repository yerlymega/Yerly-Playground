---
name: vibe-qa-design
description: >-
  Deterministic test case design linked 100% to Acceptance Criteria (AC).
  Use when Yerly asks to design test cases, write BDD Gherkin scenarios,
  or construct Katalon/Appium test suites.
---

# /vibe-qa-design — Deterministic Test Case Design & AC Traceability Mode

> **Mode:** Test Case Architecture, BDD Gherkin Design & Atomic Automation Scaffolding  
> **Enterprise Standard:** Bank Mega QA Automation Standard / Katalon Studio 9.x+  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-qa-design`

---

## 1. Visi & Filosofi Perancangan Uji Deterministik

Test case yang ambigu (*"Coba login lalu cek apakah berhasil"*) menyebabkan automasi yang rapuh dan rentan salah interpretasi.

`/vibe-qa-design` merancang skenario pengujian yang **deterministik, terkuantifikasi, dan tertaut 100% pada Acceptance Criteria (AC)** dengan memadukan sintaks BDD Gherkin dan struktur otomasi modular Page Object Model (POM).

```
┌─────────────────────────────────────────────────────────────┐
│                    DESIGN AXIOM                             │
│  "Every test step must have exactly one precondition, one   │
│   deterministic trigger, and one unambiguous assertion."    │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Standar Dekonstruksi Skenario (BDD Gherkin & BVA)

Setiap kebutuhan bisnis didekonstruksi menggunakan kombinasi **Equivalence Partitioning (EP)** dan **Boundary Value Analysis (BVA)**:

```gherkin
Feature: Transfer Dana Antarbank via BI-FAST di M-Smile
  Sebagai nasabah terverifikasi M-Smile
  Saya ingin mentransfer dana ke rekening bank lain secara instan
  Agar transaksi bisnis saya selesai dengan biaya terjangkau

  Background:
    Given Nasabah telah berhasil login ke aplikasi M-Smile
    And Saldo tabungan aktif nasabah minimal Rp 50.000

  @P0 @Positive @Smoke
  Scenario Outline: Transfer BI-FAST dengan nominal valid dan saldo mencukupi
    When Nasabah memilih menu "Transfer" -> "Antar Bank"
    And Nasabah memilih metode transfer "BI-FAST"
    And Nasabah memasukkan bank tujuan "<BankTujuan>" dan rekening "<RekTujuan>"
    And Nasabah memasukkan nominal transaksi sebesar <Nominal>
    And Nasabah menekan tombol "Lanjut"
    Then Sistem menampilkan halaman Konfirmasi Transfer dengan biaya Rp 2.500
    When Nasabah memasukkan M-PIN "123456" yang valid
    Then Sistem menampilkan layar Resi Sukses dengan status "BERHASIL"
    And Saldo tabungan terpotong sebesar <Nominal> + 2500

    Examples:
      | BankTujuan | RekTujuan        | Nominal   | Catatan            |
      | BCA        | 0123456789       | 10000     | Batas minimum BVA  |
      | MANDIRI    | 1340009876543    | 500000    | Nominal wajar      |
      | BRI        | 001901000123301  | 250000000 | Batas maksimum BVA |

  @P0 @Negative
  Scenario: Transfer BI-FAST gagal karena saldo tidak mencukupi
    When Nasabah memilih metode transfer "BI-FAST"
    And Nasabah memasukkan nominal transaksi "1000000000" (melebihi saldo)
    And Nasabah menekan tombol "Lanjut"
    Then Sistem menampilkan dialog peringatan "Saldo Anda tidak mencukupi"
    And Tombol konfirmasi M-PIN tidak dapat diakses
```

---

## 3. Strict Atomic Test Case Protocol (Anti-Missing Script Standard)

> [!CAUTION]
> **Katalon Integrity Invariant**: DILARANG KERAS membuat file Test Case `.tc` baru semata-mata sebagai placeholder kosong. Setiap kali membuat test case baru, Yerly **WAJIB SECARA ATOMIK & SIMULTAN** membuat 4 berkas/folder pasangannya:

```
Test Cases/
└── Transfer/
    └── TC_Transfer_BIFAST_Min.tc                  <-- 1. XML Descriptor & Variable Links
Scripts/
└── Transfer/
    └── TC_Transfer_BIFAST_Min/                    <-- 2. Folder Script Pasangan
        ├── Script1727250000000.groovy             <-- 3. Source Code Groovy Eksekusi
        └── Script1727250000000.groovy.meta        <-- 4. XML Metadata AST IDE Parser
```

### Template Berkas Atomik Baku

#### 1. File Descriptor `.tc` (`Test Cases/.../TC_Name.tc`)
```xml
<?xml version="1.0" encoding="UTF-8"?>
<TestCaseEntity>
   <description>Verifikasi transfer BI-FAST batas minimum Rp 10.000</description>
   <name>TC_Transfer_BIFAST_Min</name>
   <tag>Transfer;BIFAST;P0</tag>
   <comment></comment>
   <testCaseGuid>e8a1c4b2-9f3d-4c8a-bb01-202609250001</testCaseGuid>
   <variableLinks>
      <testDataLinkId></testDataLinkId>
      <type>DEFAULT</type>
      <value></value>
      <variableId>v_amount</variableId>
   </variableLinks>
   <variable>
      <defaultValue>'10000'</defaultValue>
      <description>Nominal transfer uji</description>
      <id>v_amount</id>
      <masked>false</masked>
      <name>v_amount</name>
   </variable>
</TestCaseEntity>
```

#### 2. Companion Metadata `.groovy.meta` (`Scripts/.../Script<ts>.groovy.meta`)
```xml
<?xml version="1.0" encoding="UTF-8"?>
<groovyTreeModel version="3.0.0">
   <info>Katalon Studio Groovy AST Metadata</info>
</groovyTreeModel>
```

---

## 4. Alur Multi-Aktor Perbankan (Maker - Checker - Signer)

Untuk fitur perbankan yang melibatkan segregasi tugas (*Segregation of Duties / SoD*), perancangan skenario memisahkan tahapan aktor secara modular:

```mermaid
flowchart LR
    M["Aktor 1: Maker<br/>(Input Data & Inisiasi)"] --> C["Aktor 2: Checker<br/>(Verifikasi Parameter & AC)"]
    C --> S["Aktor 3: Signer<br/>(Otorisasi Akhir & Release)"]
    S --> V["Aktor 4: System Verifier<br/>(Cek Core Banking Ledger)"]
```

---

## 5. Checklist Delivery /vibe-qa-design

```markdown
[ ] Seluruh skenario pengujian memiliki ID unik, prioritas P0-P3, dan tipe (Positive/Negative).
[ ] Tidak ada test case `.tc` yang dibuat tanpa pasangan folder dan file Groovy (`.tc` + `.groovy` + `.meta`).
[ ] Input variabel telah terparameterisasi dan siap dihubungkan ke data sheet (`vibe-qa-data`).
[ ] Assertion terdefinisi secara kuantitatif (bukan teks generik).
[ ] Skrip mematuhi aturan brace depth Groovy (depth == 0) dan tidak memanggil method fiktif.
```

---
*Enterprise QA Autonomous Assurance — Yerly*
