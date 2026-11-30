---
name: vibe-qa-plan
description: >-
  Risk-based QA Test Strategy, Blast Radius Scoring, and Requirements Traceability Matrix (RTM) mode.
  Use when Yerly asks to plan test coverage, calculate feature blast radius, and establish QA test gates.
---

# /vibe-qa-plan — Risk-Based Test Strategy & Planning Mode

> **Mode:** QA Test Planning, Risk Analysis & Requirements Traceability Matrix (RTM)  
> **Enterprise Standard:** Bank Mega Quality Assurance Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-qa-plan`

---

## 1. Visi & Filosofi Perencanaan Uji Berbasis Risiko

Perencanaan pengujian yang naif mencoba menguji 100% dari semua kemungkinan kombinasi secara membabi buta—hal ini menyebabkan *QA bottleneck* dan lambatnya rilis.

`/vibe-qa-plan` menerapkan pendekatan **Risk-Based Testing (RBT)** yang memprioritaskan cakupan uji berdasarkan dampak bisnis finansial dan *blast radius* teknis dari perubahan kode.

```
┌─────────────────────────────────────────────────────────────┐
│                    TEST PLANNING AXIOM                      │
│  "Test resources are finite; risk is not. Spend 80% of      │
│   verification energy on the 20% high-blast-radius vectors."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Model Skor Risiko & Blast Radius ($R_{\text{score}}$)

Setiap fitur atau modul dievaluasi menggunakan formula pembobotan matematis:

$$R_{\text{score}} = (I_{\text{business}} \times 0.40) + (L_{\text{frequency}} \times 0.30) + (B_{\text{blast\_radius}} \times 0.30)$$

### Parameter Pembobotan (Skala 1 - 5)

| Parameter | Definisi | Skala 1 (Rendah) | Skala 5 (Ekstrem) |
| :--- | :--- | :--- | :--- |
| **$I_{\text{business}}$ (Business Impact)** | Dampak kerugian finansial, reputasi, atau regulasi jika fitur gagal | Informasi statis / FAQ / Banner promosi | Transaksi finansial, transfer saldo, pembayaran pinjaman |
| **$L_{\text{frequency}}$ (Usage Likelihood)** | Frekuensi eksekusi fitur oleh nasabah setiap hari | Fitur pengaturan tema / ganti profil | Login harian, cek saldo, QRIS payment |
| **$B_{\text{blast\_radius}}$ (Blast Radius)** | Seberapa banyak subsistem atau modul lain yang bergantung pada perubahan ini | Modul independen terisolasi | Modul autentikasi inti, database session, gateway transfer antarbank |

### Matriks Klasifikasi Prioritas

| Rentang Skor ($R_{\text{score}}$) | Prioritas Uji | Cakupan Pengujian Wajib | Target Automasi |
| :---: | :---: | :--- | :---: |
| **$4.0 \dots 5.0$** | **P0 (Critical Smoke)** | Positif, Negatif, Timeout, Concurrency, Zero-Balance, OTP Brute-Force | 100% Automasi |
| **$3.0 \dots 3.9$** | **P1 (Core Functional)** | Seluruh variasi data valid & invalid, batas limit transfer harian | $\ge 90\%$ Automasi |
| **$2.0 \dots 2.9$** | **P2 (Edge Case)** | Validasi input teks karakter unik, mode offline/airplane, orientasi | $\ge 70\%$ Automasi |
| **$1.0 \dots 1.9$** | **P3 (Cosmetic/Ergonomic)** | Spacing UI, padding icon, font contrast, typo wording | Visual Review / Manual |

---

## 3. Matriks Keterlacakan Kebutuhan (RTM Schema)

Setiap pengujian wajib terpetakan 100% ke Acceptance Criteria hulu. Schema artefak `rtm-matrix.json`:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "project": "Revamp M-Smile Bank Mega",
  "module": "Transfer Antarbank BI-FAST",
  "generated_at": "2026-09-25T14:50:00Z",
  "traceability": [
    {
      "req_id": "REQ-TRF-001",
      "story_id": "JIRA-MSMILE-4021",
      "ac_id": "AC-01",
      "ac_description": "Nasabah dapat transfer BI-FAST nominal Rp 10.000 s/d Rp 250.000.000 dengan biaya Rp 2.500",
      "test_cases": [
        {
          "tc_id": "TC-TRF-FAST-001",
          "title": "Transfer BI-FAST nominal minimum Rp 10.000 saldo mencukupi",
          "priority": "P0",
          "type": "POSITIVE",
          "automation_script": "Test Cases/Transfer/TC_Transfer_BIFAST_Min_Amount"
        },
        {
          "tc_id": "TC-TRF-FAST-002",
          "title": "Transfer BI-FAST saldo tidak mencukupi (Saldo < Nominal + Biaya)",
          "priority": "P0",
          "type": "NEGATIVE",
          "automation_script": "Test Cases/Transfer/TC_Transfer_BIFAST_Insufficient_Balance"
        }
      ]
    }
  ]
}
```

---

## 4. Alur Kerja Eksekusi /vibe-qa-plan

```mermaid
flowchart TD
    IN["Input: Dokumen BRD / FSD / Jira Ticket / PR Diff"] --> S1["1. Deconstruct Requirements<br/>(Identifikasi AC, User Journey, Actor)"]
    S1 --> S2["2. Calculate Risk Score ($R_{\text{score}}$)<br/>(Dampak Bisnis, Frekuensi, Blast Radius)"]
    S2 --> S3["3. Formulate Test Strategy<br/>(P0-P3 Allocation, Test Environments, Device Matrix)"]
    S3 --> S4["4. Build RTM Matrix<br/>(Traceability 100% Hulu ke Hilir)"]
    S4 --> OUT["Output Deliverables:<br/>- test-plan.md<br/>- rtm-matrix.json"]
```

### Parameter Perintah
```bash
# Perencanaan uji dari dokumen spesifikasi
/vibe-qa-plan --doc=docs/requirements/FSD_BIFAST_v2.pdf

# Perencanaan uji berbasis blast radius git diff
/vibe-qa-plan --diff=origin/master..feature/transfer-revamp

# Perencanaan uji cepat untuk sebuah modul tertentu
/vibe-qa-plan --module=PaymentQRIS --priority=P0,P1
```

---

## 5. Checklist Delivery /vibe-qa-plan

```markdown
[ ] Skor risiko ($R_{\text{score}}$) dihitung secara matematis untuk seluruh use-case.
[ ] Kategori P0 hingga P3 terbagi jelas tanpa menumpuk semua skenario menjadi "P0".
[ ] Seluruh Acceptance Criteria (AC) memiliki pasangan Test Case di berkas RTM.
[ ] Device & Environment matrix ditentukan (misal: Device riil 554PPROJVWKFBIIR, Android 14).
[ ] Dokumen `test-plan.md` siap diserahkan ke tahap `/vibe-qa-design`.
```

---
*Enterprise QA Autonomous Assurance — Yerly*
