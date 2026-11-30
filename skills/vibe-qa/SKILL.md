---
name: vibe-qa
description: >-
  Master Autonomous QA testing pipeline orchestrator.
  Use when Yerly asks to run end-to-end QA workflows, coordinating planning,
  design, synthetic data generation, sandboxed execution, and evidence packing.
---

# /vibe-qa — Master Autonomous QA Orchestrator

> **Mode:** Autonomous Quality Assurance Pipeline Orchestrator  
> **Target Platforms:** Mobile (Katalon Studio / Appium 2.x), Web (Playwright), API (REST / GraphQL)  
> **Enterprise Standard:** Bank Mega Core QA / Revamp M-Smile Engineering Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-qa`

---

## 1. Visi & Filosofi QA Orchestrator

`/vibe-qa` adalah dirigen tertinggi pengujian perangkat lunak otonom yang mengorkestrasi 5 pilar spesialis QA secara sekuensial dan deterministik:

```mermaid
flowchart LR
    A["1. /vibe-qa plan<br/>(Risk & Blast Radius)"] --> B["2. /vibe-qa design<br/>(AC to BDD & Test Cases)"]
    B --> C["3. /vibe-qa data<br/>(Zero-PII Synthetic Data)"]
    C --> D["4. /vibe-qa run<br/>(Sandboxed Execution)"]
    D --> E["5. /vibe-qa evidence<br/>(SHA-256 Audit Pack)"]
    E --> F{"QA Gatekeeper<br/>Decision"}
    F -- "Pass Rate >= 98%<br/>Zero P0/P1 Bug" --> PASS["✅ PASS: Production / UAT Sign-Off"]
    F -- "Flaky / Failure" --> LOOP["🔄 Self-Healing Loop<br/>(/vibe-trace -> /vibe-fix)"]
```

```
┌─────────────────────────────────────────────────────────────┐
│                      QA AXIOM                               │
│  "Testing does not prove the absence of bugs; it proves     │
│   the deterministic fulfillment of Acceptance Criteria      │
│   under adversarial conditions."                            │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Peta Sub-Command & Operasional

| Sub-Command | Target Modul | Deskripsi & Luaran |
| :--- | :--- | :--- |
| `/vibe-qa plan` | [`vibe-qa-plan`](../vibe-qa-plan/SKILL.md) | Analisis dokumen hulu (BRD/FSD), kalkulasi Blast Radius ($BR$), dan pemetaan RTM. Luaran: `test-plan.md`. |
| `/vibe-qa design` | [`vibe-qa-design`](../vibe-qa-design/SKILL.md) | Dekonstruksi Acceptance Criteria menjadi Test Case BDD/Gherkin & skrip Katalon Studio (`.tc` + `.groovy`). |
| `/vibe-qa data` | [`vibe-qa-data`](../vibe-qa-data/SKILL.md) | Generator data uji sintetis terisolasi, pembuatan file `.dat`, dan masking ketat data sensitif nasabah. |
| `/vibe-qa run` | [`vibe-qa-run`](../vibe-qa-run/SKILL.md) | Eksekusi otomatis deterministik di sandbox perangkat/emulator dengan penanganan crash & watchdog. |
| `/vibe-qa evidence` | [`vibe-qa-evidence`](../vibe-qa-evidence/SKILL.md) | Kompilasi paket bukti audit kriptografis `evidence-pack.json` ber-hash SHA-256 untuk sign-off resmi. |
| `/vibe-qa --full` | **Full Pipeline** | Menjalankan seluruh sekuens 1 s/d 5 dari awal hingga akhir secara otonom. |

---

## 3. The 4-Pillar Quality Gatekeeper Standard

Sebelum sebuah suite pengujian dinyatakan **SIGN-OFF READY**, gatekeeper `/vibe-qa` memvalidasi 4 kriteria mutlak:

1. **Coverage Gate**: 100% Acceptance Criteria (AC) pada PRD/User Story memiliki minimal 1 test case positif dan 1 test case negatif.
2. **Defect Threshold Gate**: 
   - **P0 (Critical/Blocker)**: 0 toleransi.
   - **P1 (High Functional)**: 0 toleransi.
   - **P2 (Medium/Edge)**: Maksimal 2 (wajib ada rencana mitigasi tertulis).
   - **P3 (Cosmetic)**: Lolos evaluasi visual UI.
3. **Determinism Gate**: Test case lolos verifikasi *flakiness* (wajib stabil dalam 3x eksekusi berturut-turut pada lingkungan uji yang sama).
4. **Data Hygiene Gate**: Tidak ada satu pun nomor rekening nasabah asli, NIK, CVV, atau token otentikasi yang tercatat di file laporan atau log output (*Strict Zero PII Invariant*).

---

## 4. Alur Integrasi Mandiri (Self-Healing Loop)

Ketika terjadi kegagalan saat eksekusi `/vibe-qa run`:

```mermaid
sequenceDiagram
    participant Runner as /vibe-qa run
    participant LoopEngine as Looping Engine (S8:CIRCUIT)
    participant Trace as /vibe-trace
    participant Fix as /vibe-fix-test
    participant Gate as QA Gatekeeper

    Runner->>LoopEngine: Test Failed: NoSuchElementException
    LoopEngine->>Trace: Ekstraksi UI Hierarchy & Stack Trace
    Trace-->>Fix: Root Cause: Selector Bergeser / Layout Shift
    Fix->>Fix: Mutasi Selector (Accessibility ID / Image Match)
    Fix->>Runner: Re-run Skenario Terisolasi (Attempt 2/3)
    alt Re-run Sukses
        Runner->>Gate: Lapor Sembuh (Healed & Verified)
    else 3x Gagal
        Runner->>LoopEngine: Trip Circuit Breaker
        LoopEngine-->>Yerly: Eskalasi via ask_question (Butuh Keputusan Arsitektural)
    end
```

---

## 5. Checklist Delivery /vibe-qa

Sebelum memberikan konfirmasi hasil QA ke Yerly:

```markdown
[ ] Seluruh sub-tahap (Plan -> Design -> Data -> Run -> Evidence) selesai atau sesuai scope perintah.
[ ] Laporan ringkasan memuat metrik: Total Tests, Passed, Failed, Skipped, Execution Duration.
[ ] Bukti uji terkompilasi dalam folder bukti tanpa data PII riil nasabah.
[ ] Script pengujian terikat kuat ke Object Repository resmi dan mengikuti standar AST kurawal seimbang.
```

---
*Enterprise QA Autonomous Assurance — Yerly*
