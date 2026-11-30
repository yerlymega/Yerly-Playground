---
name: vibe-req
description: >-
  Product Requirements Document (PRD), System Analysis, and Scope Definition mode.
  Use when Yerly asks to break down requirements, analyze system scope, explore edge cases,
  map user journeys, and establish business logic boundaries before writing code.
---

# /vibe-req — Product Requirements Document (PRD) & Scope Definition Mode

> **Mode:** Requirements Engineering, Business Analysis & Scope Boundary Specification  
> **Enterprise Standard:** Bank Mega Product Specification Standard / Gherkin AC Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-req`

---

## 1. Visi & Filosofi Rekayasa Kebutuhan (Requirements First)

Kode yang ditulis sebelum kebutuhannya jelas adalah sumber utama pemborosan waktu rekayasa. Fitur yang salah arah membutuhkan waktu 10x lipat lebih lama untuk diperbaiki dibandingkan merumuskannya secara benar sejak awal.

`/vibe-req` adalah arsitek spesifikasi produk yang **mendekonstruksi keinginan bisnis menjadi batasan sistem yang presisi, memetakan user journey perbankan, mengeksplorasi edge case ekstrem, dan merumuskan Acceptance Criteria (AC) dalam sintaks Gherkin yang dapat langsung diuji**.

```
┌─────────────────────────────────────────────────────────────┐
│                    REQUIREMENTS AXIOM                       │
│  "Ambiguity in requirements becomes bugs in production.     │
│   Define boundaries, actors, and edge cases before code."   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. The 4-Pillar Requirement Deconstruction Framework

Setiap kebutuhan baru dibedah ke dalam 4 pilar struktural:

```mermaid
flowchart TD
    RAW["Permintaan Bisnis / Ide Fitur Mentah"] --> P1["1. Business Drivers & Success Metrics<br/>(Tujuan Bisnis, KPI, SLA Latensi, Regulasi BI/OJK)"]
    RAW --> P2["2. Actor Hierarchy & Personas<br/>(Nasabah, Maker, Checker, Signer, Admin, Auditor)"]
    RAW --> P3["3. Functional Capabilities & Journey<br/>(Happy Path, Fallback Alur, Error Dialogs)"]
    RAW --> P4["4. Non-Functional Invariants<br/>(Performance P99 < 800ms, Zero PII, Keamanan OWASP)"]
    
    P1 --> PRD["Dokumen Spesifikasi Produk (PRD.md)"]
    P2 --> PRD
    P3 --> PRD
    P4 --> PRD
```

---

## 3. Matriks Eksplorasi Kasus Ekstrem (Edge Case Matrix)

Yerly secara proaktif menguji batas logika bisnis sebelum pengkodean dimulai:

| Kategori Skenario | Skenario Ekstrem (*What-If*) | Perilaku Sistem yang Diwajibkan |
| :--- | :--- | :--- |
| **Financial Boundaries** | Saldo tepat Rp 0 atau saldo persis sama dengan biaya transfer | Cegah transaksi, tampilkan dialog saldo kurang sebelum input M-PIN. |
| **Concurrency** | Nasabah menekan tombol "Bayar" 2x sangat cepat (double-tap) | Terapkan idempotency key di backend, disable tombol seketika saat tap 1. |
| **Network Interrupt** | Koneksi internet terputus tepat saat proses debet rekening | Jangan debet ulang; arahkan ke layar "Transaksi Sedang Diproses" dengan referensi status. |
| **Session Expiry** | Nasabah mendiamkan layar konfirmasi selama > 5 menit | Auto-logout aman, hapus form payload sensitif dari memori perangkat. |
| **Invalid Characters** | Input nominal mengandung simbol `-`, `.`, atau karakter Unicode | Sanitasi input; hanya terima karakter angka positif integer. |

---

## 4. Format Baku Acceptance Criteria (Strict BDD Gherkin)

Setiap use case pada dokumen PRD wajib dilengkapi kriteria penerimaan yang terdefinisi secara kuantitatif:

```gherkin
Scenario: [AC-TRF-01] Validasi saldo minimum sebelum transfer BI-FAST
  Given Nasabah berada di halaman input nominal transfer BI-FAST
  And Saldo aktif tabungan nasabah bernilai Rp 50.000
  When Nasabah memasukkan nominal transfer Rp 48.000 (Biaya admin Rp 2.500)
  Then Tombol "Lanjut" dinonaktifkan
  And Muncul pesan kesalahan inline: "Saldo tidak mencukupi untuk biaya transaksi"
```

---

## 5. Checklist Delivery /vibe-req

```markdown
[ ] Sasaran bisnis dan batasan teknis didefinisikan secara konkret.
[ ] Seluruh aktor (Customer, Maker, Checker) memiliki batasan wewenang jelas.
[ ] Matriks skenario ekstrem (Edge Cases) teridentifikasi lengkap.
[ ] Acceptance Criteria ditulis dalam format BDD Gherkin yang unambiguous.
[ ] Dokumen PRD siap diserahkan ke /vibe-ticket atau /vibe-arch.
```

---
*Enterprise SDLC Engineering — Yerly*
