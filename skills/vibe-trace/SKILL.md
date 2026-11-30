---
name: vibe-trace
description: >-
  Live incident telemetry, stack trace forensics, and reproducible failure script generation.
  Use when an incident occurs in UAT/Production and Yerly asks to trace live logs,
  reproduce the issue, and generate a root_cause_report.json.
---

# /vibe-trace — Live Incident Telemetry & Failure Reproducer Mode

> **Mode:** Live Telemetry Extraction, Incident Tracing & Minimal Reproducible Example (MRE) Synthesis  
> **Enterprise Standard:** Bank Mega Observability Standard / Telemetry Protocol  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-trace`

---

## 1. Visi & Filosofi Penelusuran Insiden Presisi (Telemetry Tracing)

Bug yang tidak bisa direproduksi adalah bug yang tidak bisa diperbaiki secara tuntas. Mencoba memperbaiki bug tanpa skrip reproduksi sering kali hanya menutupi gejala permukaan.

`/vibe-trace` menangkap **telemetri live berdensitas tinggi (High-SNR Telemetry), membedah state aplikasi saat insiden terjadi, dan mensintesis skrip reproduksi minimal (MRE) yang dapat memicu error dalam hitungan detik**.

```
┌─────────────────────────────────────────────────────────────┐
│                    TELEMETRY AXIOM                          │
│  "If you cannot deterministically reproduce a bug in        │
│   isolation, your proposed fix is merely a guess."          │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Saluran Pengambilan Telemetri Lapangan (Telemetry Channels)

`/vibe-trace` menarik data dari 4 saluran observabilitas utama secara paralel:

```mermaid
flowchart TD
    INC["Live Incident / Test Failure"] --> C1["1. Mobile UI Hierarchy<br/>(Appium Page Source XML Snapshot)"]
    INC --> C2["2. Process Logs & Console<br/>(High-SNR Filtered Stderr/Stdout)"]
    INC --> C3["3. Network & API Telemetry<br/>(HTTP Status, Endpoint, Payload Dumps)"]
    INC --> C4["4. Runtime State Snapshot<br/>(Local Storage, Session Tokens, Memory)"]
    
    C1 --> AGG["Telemetry Aggregator & Forensic Engine"]
    C2 --> AGG
    C3 --> AGG
    C4 --> AGG
    
    AGG --> MRE["Minimal Reproducible Example (reproduce_issue.groovy)"]
    AGG --> REP["Incident Report (root_cause_report.json)"]
```

---

## 3. Sintesis Skrip Reproduksi Minimal (MRE Generator)

Yerly secara otomatis menghasilkan skrip reproduksi mandiri (*Minimal Reproducible Example*) yang mengekstrak use case bermasalah tanpa memerlukan rangkaian navigasi penuh yang panjang:

### Contoh MRE Groovy (`scratch/reproduce_issue_fast.groovy`)
```groovy
// MRE: Menguji kegagalan parsing dialog saldo tanpa perlu login dari awal
import com.kms.katalon.core.util.KeywordUtil
import com.kms.katalon.core.testobject.ObjectRepository as findTestObject
import com.kms.katalon.core.mobile.keyword.MobileBuiltInKeywords as Mobile
import com.kms.katalon.core.model.FailureHandling

KeywordUtil.logInfo("[MRE] Memverifikasi kegagalan dialog saldo kurang...")
def targetObject = findTestObject('Object Repository/Transfer/dialog_SaldoKurang')

// Verifikasi langsung dengan timeout pendek untuk membuktikan keberadaan bug
boolean isPresent = Mobile.waitForElementPresent(targetObject, 3, FailureHandling.OPTIONAL)
if (!isPresent) {
    KeywordUtil.markFailed("[MRE CONFIRMED BUG]: Dialog saldo kurang gagal terdeteksi! Root cause: Layout shift.")
}
```

---

## 4. Schema Laporan Akar Masalah (`root_cause_report.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "incident_id": "INC-20260925-001",
  "detected_at": "2026-09-25T14:55:00Z",
  "severity": "P1",
  "component": "Transfer BI-FAST Confirmation Dialog",
  "symptom": "NoSuchElementException pada tombol btn_Lanjut",
  "ground_zero": {
    "file": "Keywords/com/bankmega/screens/TransferScreen.groovy",
    "line": 42,
    "method": "tapTombolLanjut"
  },
  "runtime_telemetry": {
    "device": "554PPROJVWKFBIIR",
    "active_package": "com.bankmega.msmiledev",
    "ui_hierarchy_snapshot": "reports/dumps/incident_source.xml"
  },
  "root_cause_summary": "Tombol Lanjut dibungkus oleh ViewGroup baru di React Native v8.13.12, mematahkan XPath absolut //hierarchy/...[12].",
  "recommended_fixer": "/vibe-fix-test",
  "remediation_action": "Standarisasikan locator ke Accessibility ID: 'Lanjut'."
}
```

---

## 5. Checklist Delivery /vibe-trace

```markdown
[ ] Telemetri dari keempat saluran terkumpul dan disaring dengan rasio sinyal tinggi (SNR > 0.85).
[ ] Titik ledakan pertama (Ground Zero) teridentifikasi hingga nama file dan nomor baris.
[ ] Skrip reproduksi mandiri (MRE) berhasil dibuat dan dapat dieksekusi terpisah.
[ ] Berkas `root_cause_report.json` tervalidasi dan siap dialirkan ke `/vibe-fix`.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*
