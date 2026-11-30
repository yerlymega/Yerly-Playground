---
name: vibe-ticket
description: >-
  Standardized Jira, Linear, and GitHub Issue ticket generation mode.
  Use when Yerly asks to create feature tickets, bug reports, user stories,
  acceptance criteria (Gherkin), Definition of Done, or task estimation.
---

# /vibe-ticket — Standardized Enterprise Ticket & Sprint Specification Mode

> **Mode:** Engineering Ticket Generation, User Story Sizing & DoD Specification  
> **Target Trackers:** Jira Software, Linear, GitHub Issues  
> **Enterprise Standard:** Bank Mega Agile Delivery & QA Traceability Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-ticket`

---

## 1. Visi & Filosofi Spesifikasi Tiket Berdaya Eksekusi Tinggi

Tiket yang buruk (*"Tolong perbaiki login"*) memaksa developer menebak kebutuhan, memicu bolak-balik tanya jawab, dan menghasilkan bug di QA.

`/vibe-ticket` menyusun tiket sprint enterprise yang **lengkap, tidak ambigu, dilengkapi kriteria penerimaan Gherkin, kontrak teknis, estimasi kompleksitas (Story Points), dan Definition of Done (DoD) yang ketat**.

```
┌─────────────────────────────────────────────────────────────┐
│                     TICKET AXIOM                            │
│  "A good ticket gives a developer zero reason to guess and  │
│   gives QA an exact matrix of scenarios to verify."         │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Template Standar Feature Ticket (Jira / Linear / GitHub)

```markdown
### 🎫 [JIRA-MSMILE-XXXX] [Module] <Action> for <Actor> to <Outcome>

**Type**: Feature / User Story / Tech Debt  
**Priority**: P0 (Blocker) | P1 (High) | P2 (Medium) | P3 (Low)  
**Estimation**: `3 SP` (Fibonacci 1, 2, 3, 5, 8)  
**Components**: `Mobile-Android`, `API-Backend`, `QA-Automation`

#### 1. Background & Business Value
<Penjelasan ringkas latar belakang inisiatif, regulasi, atau masalah pengguna yang diselesaikan>

#### 2. User Story
- **As a**: Nasabah M-Smile aktif terverifikasi
- **I want to**: Melakukan transfer dana antarbank via metode BI-FAST
- **So that**: Transaksi terkirim real-time dengan biaya admin hemat Rp 2.500

#### 3. Acceptance Criteria (BDD Gherkin)
- [ ] **Scenario 1: Happy Path (Saldo Mencukupi)**
  - **Given** Nasabah login dan memiliki saldo aktif minimal Rp 50.000
  - **When** Nasabah input rekening tujuan valid dan nominal Rp 20.000 via BI-FAST
  - **And** Nasabah memasukkan M-PIN valid
  - **Then** Sistem mendebet Rp 22.500 dan menampilkan layar Resi Sukses
- [ ] **Scenario 2: Saldo Tidak Mencukupi**
  - **Given** Saldo aktif nasabah Rp 10.000
  - **When** Nasabah memasukkan nominal Rp 10.000 (biaya Rp 2.500)
  - **Then** Tombol Lanjut dinonaktifkan dengan peringatan "Saldo Kurang"

#### 4. Technical Specifications & Contracts
- **Endpoint**: `POST /api/v2/transfer/bi-fast`
- **Headers**: `Authorization: Bearer <JWT>`, `X-Idempotency-Key: <UUID>`
- **Database**: Insert row ke tabel `transactions` dengan status `PENDING` $\rightarrow$ `SUCCESS`

#### 5. Definition of Done (DoD)
- [ ] Logika terimplementasi dan lolos Code Review (PR Approved tanpa Blocker).
- [ ] Unit test pass dengan line coverage $\ge 85\%$.
- [ ] **Atomic Automation Script Pasangan**: File `.tc` terbuat bersamaan dengan folder `Scripts/<path>`, file `.groovy` ber-brace depth seimbang (`depth == 0`), dan file pendamping `.groovy.meta`.
- [ ] Zero PII nasabah riil di code, commit log, maupun fixtures.
- [ ] API contract teruji di Postman / automated contract tests.
```

---

## 3. Template Standar Bug Ticket

```markdown
### 🐞 [BUG-MSMILE-XXXX] [Module] <Symptom on Trigger Condition>

**Severity**: `P0 - Blocker` | `P1 - High` | `P2 - Medium` | `P3 - Low`  
**App Build**: `v8.13.12 (Build 412)` | **Device**: `Android 14 (API 34)`  
**Environment**: `UAT Staging`

#### 1. Ringkasan Kegagalan
<Penjelasan ringkas apa yang rusak dan saat kondisi apa terjadi>

#### 2. Steps to Reproduce (STR)
1. Buka aplikasi M-Smile dan login sebagai nasabah valid.
2. Navigasi ke menu `Transfer` -> `Antar Bank` -> `BI-FAST`.
3. Input nomor rekening bank tujuan dan nominal Rp 10.000.
4. Tekan tombol `Lanjut`.

#### 3. Expected vs Actual Behavior
- **Expected**: Sistem menampilkan dialog konfirmasi transfer beserta rincian nama penerima.
- **Actual**: Aplikasi melempar `NoSuchElementException` / freeze pada tombol Lanjut akibat layout shift.

#### 4. Bukti Telemetri & Log
- Screenshot / Video: `reports/evidence/TC_Transfer_Failed.png`
- Stack trace Ground Zero:
  ```text
  com.kms.katalon.core.exception.StepFailedException: Object 'Object Repository/Transfer/btn_Lanjut' not found
      at com.bankmega.screens.TransferScreen.tapTombolLanjut(TransferScreen.groovy:42)
  ```

#### 5. Analisis Akar Masalah & Rekomendasi
- Root Cause: Tombol `btn_Lanjut` dibungkus ViewGroup baru di update React Native terkini.
- Fix: Standarisasikan Object Repository ke Accessibility ID `btn_Lanjut_Konfirmasi`.
```

---

## 4. Checklist Delivery /vibe-ticket

```markdown
[ ] Format tiket sesuai target tracker (Jira Markdown, Linear, GitHub Issues).
[ ] User Story dan Acceptance Criteria ditulis dalam format terstruktur.
[ ] Checklist Definition of Done (DoD) mencakup kewajiban atomic test pair (.tc + .groovy + .meta).
[ ] Zero PII tercantum di tiket (menggunakan data mock perbankan).
```

---
*Enterprise SDLC Engineering — Yerly*
