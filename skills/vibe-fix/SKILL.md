---
name: vibe-fix
description: >-
  Master Incident Remediation & Fix Gateway.
  Use when Yerly reports bugs, broken builds, failed tests, runtime crashes,
  or security alerts and needs intelligent routing to the 5 specialized domain fixers:
  /vibe-fix-test, /vibe-fix-build, /vibe-fix-logic, /vibe-fix-sec, or /vibe-fix-data.
---

# /vibe-fix — Master Incident Remediation & Surgical Fix Gateway

> **Mode:** Master Remediation Orchestrator, Incident Triage & Surgical Patch Routing  
> **Enterprise Standard:** Bank Mega Engineering Remediation Standard / Verification Gate  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-fix`

---

## 1. Visi & Filosofi Perbaikan Bedah (Surgical Remediation)

Perbaikan bug yang sembarangan (*shotgun fixing*) sering kali menimbulkan dua masalah baru untuk setiap satu masalah yang diselesaikan.

`/vibe-fix` adalah gerbang komando utama yang **mendiagnosis jenis kegagalan, merutekannya ke sub-fixer domain spesifik, menerapkan perbaikan bedah ber-blast radius minimal, dan membuktikan kesembuhan melalui gerbang verifikasi deterministik**.

```
┌─────────────────────────────────────────────────────────────┐
│                      FIX AXIOM                              │
│  "Every fix must be surgical: touch only the affected lines,│
│   prove zero regression, and verify before declaring done." │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Matriks Perutean Cerdas (Intelligent Routing Matrix)

Berdasarkan analisis error dari `/vibe-trace` atau laporan Yerly, `/vibe-fix` secara instan merutekan pengerjaan:

```mermaid
flowchart TD
    ERR["Laporan Insiden / Error Input"] --> CLASS{"Klasifikasi Domain Masalah"}
    
    CLASS -- "Selector patah / Test timeout / Flaky" --> F1["/vibe-fix-test<br/>(QA Automation & Locator Medic)"]
    CLASS -- "Compile error / Type clash / Build crash" --> F2["/vibe-fix-build<br/>(Compiler & Bundler Medic)"]
    CLASS -- "NullPointerException / Logic error / State" --> F3["/vibe-fix-logic<br/>(Runtime Logic Surgeon)"]
    CLASS -- "Secret leak / OWASP / CVE / Token expose" --> F4["/vibe-fix-sec<br/>(Security Vulnerability Medic)"]
    CLASS -- "Excel formula rusak / Corrupt fixtures / PII" --> F5["/vibe-fix-data<br/>(Data Integrity Repair)"]
```

| Domain Masalah | Sub-Fixer Spesialis | Indikasi Error Khas |
| :--- | :--- | :--- |
| **QA / Automasi** | [`vibe-fix-test`](../vibe-fix-test/SKILL.md) | `NoSuchElementException`, `StaleElementReference`, test case patah |
| **Build / Kompilasi** | [`vibe-fix-build`](../vibe-fix-build/SKILL.md) | `groovyc error`, `tsc error`, TypeScript mismatch, bundler crash |
| **Logika Runtime** | [`vibe-fix-logic`](../vibe-fix-logic/SKILL.md) | `NullPointerException`, `TypeError: undefined`, boundary off-by-one |
| **Keamanan / Audit** | [`vibe-fix-sec`](../vibe-fix-sec/SKILL.md) | Kredensial bocor di Git, CVE dependency, SQLi, XSS, insecure headers |
| **Integritas Data** | [`vibe-fix-data`](../vibe-fix-data/SKILL.md) | Formula Excel `#REF!`/`#VALUE!`, corrupt mock data, missing `.dat` |

---

## 3. Protokol Perbaikan Bedah (Surgical Patch Rules)

1. **Minimal Blast Radius**: Hanya edit baris kode yang menjadi akar masalah. Dilarang merombak method atau helper di sekitarnya secara sepihak (*Anti-Scope Creep*).
2. **Invarian Keseimbangan AST**: Setiap modifikasi Groovy wajib mempertahankan kurawal seimbang (`depth == 0`).
3. **No Phantom API Calls**: Tidak boleh memanggil method yang tidak ada (misal `KeywordUtil.logWarn`).

---

## 4. Siklus Pembuktian Mandiri (Verify-Before-Declare-Done)

```mermaid
sequenceDiagram
    participant Fixer as Sub-Fixer Domain
    participant Engine as Looping Engine (S8/S9)
    participant Runner as Test Runner / Compiler
    participant User as Yerly

    Fixer->>Runner: Terapkan Patch Bedah
    Fixer->>Runner: Jalankan Uji Verifikasi Ulang (MRE / Test Case)
    alt Uji Lolos (Exit Code 0)
        Runner-->>Fixer: Verifikasi Sukses
        Fixer-->>User: ✅ Laporkan Berhasil dengan Bukti Diff
    else Uji Gagal (Strike 1/2)
        Runner-->>Engine: Error Persists
        Engine->>Fixer: Mutasi Hipotesis Perbaikan (Max 3 Percobaan)
    else 3x Berturut-turut Gagal (Strike 3)
        Engine-->>User: 🛑 Trip Circuit Breaker: Eskalasi via ask_question
    end
```

---

## 5. Checklist Delivery /vibe-fix

```markdown
[ ] Domain masalah terklasifikasikan ke sub-fixer yang tepat.
[ ] Perbaikan bersifat bedah (hanya menyentuh baris target tanpa efek samping).
[ ] Verifikasi ulang dijalankan dan menghasilkan status Exit 0.
[ ] Invarian sistem (AST depth == 0, zero PII, zero fake API) tetap terjaga.
[ ] Laporan diff perubahan disajikan secara transparan ke Yerly.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*
