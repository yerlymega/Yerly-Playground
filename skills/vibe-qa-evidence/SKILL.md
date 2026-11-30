---
name: vibe-qa-evidence
description: >-
  Immutable, cryptographic SHA-256 hashed evidence pack generation mode.
  Use when Yerly asks to generate evidence-pack.json, compile audit-ready test reports,
  or prepare compliance artifacts for QA sign-off.
---

# /vibe-qa-evidence — Cryptographic Evidence Pack & Audit Trail Mode

> **Mode:** QA Audit Evidence Compiler, Cryptographic Hashing & UAT Sign-Off Attestation  
> **Enterprise Standard:** Bank Mega Compliance & OJK IT Audit Standards  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-qa-evidence`

---

## 1. Visi & Filosofi Bukti Uji Tak Terbantahkan (Immutable Evidence)

Dalam industri perbankan yang diregulasi ketat, hasil pengujian tanpa bukti audit kriptografis dianggap tidak pernah terjadi (*if it wasn't recorded with proof, it never happened*).

`/vibe-qa-evidence` mengumpulkan, menyusun, dan mengunci seluruh artefak pengujian (screenshot resi sukses, rekaman video, log eksekusi, skrip uji) ke dalam satu paket bukti **ber-hash kriptografis SHA-256 yang tidak dapat dimanipulasi**.

```
┌─────────────────────────────────────────────────────────────┐
│                    EVIDENCE AXIOM                           │
│  "Claims of test success are meaningless without immutable, │
│   verifiable cryptographic proof and complete audit trails."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Struktur Paket Bukti Uji (Evidence Directory Layout)

Setiap sesi pengujian menghasilkan folder bukti terisolasi berbasis stempel waktu:

```
reports/
└── 2026-09-25_145000_UAT_SignOff/
    ├── evidence/
    │   ├── screenshots/
    │   │   ├── TC001_Input_Nominal.png
    │   │   ├── TC001_Konfirmasi_MPIN.png
    │   │   └── TC001_Resi_Sukses_Transfer.png
    │   ├── logs/
    │   │   └── execution_sanitized.log
    │   └── dumps/
    │       └── final_page_hierarchy.xml
    ├── manifest.sha256                     <-- Berkas hash checksum seluruh file bukti
    ├── evidence-pack.json                  <-- Metadata resmi bertanda tangan digital
    └── UAT_EXECUTION_REPORT.pdf            <-- Laporan eksekutif siap sign-off
```

---

## 3. Schema Metadata Kriptografis (`evidence-pack.json`)

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "evidence_pack_id": "EP-20260925-MSMILE-001",
  "project": "Revamp M-Smile Bank Mega",
  "environment": "UAT Staging",
  "device_fingerprint": {
    "device_model": "Android Device Riil",
    "serial_number": "554PPROJVWKFBIIR",
    "os_version": "Android 14 (API 34)",
    "app_version": "com.bankmega.msmiledev v8.13.12"
  },
  "execution_metrics": {
    "total_tests": 45,
    "passed": 45,
    "failed": 0,
    "skipped": 0,
    "pass_rate_percentage": 100.0,
    "duration_seconds": 412.5
  },
  "git_provenance": {
    "branch": "master",
    "commit_hash": "d2f0a66e74b9318b76c8c1873e895781a8123456",
    "repository": "Bank-Mega-QA/Revamp_M-Smile"
  },
  "artifacts": [
    {
      "file_path": "evidence/screenshots/TC001_Resi_Sukses_Transfer.png",
      "mime_type": "image/png",
      "sha256": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
      "verification_tag": "RECEIPT_SUCCESS_VERIFIED"
    },
    {
      "file_path": "evidence/logs/execution_sanitized.log",
      "mime_type": "text/plain",
      "sha256": "4b227777d4dd1fc61c6f884f48641d02b4d121d3fd328cb08b5531fcacdabf8a",
      "verification_tag": "EXECUTION_TRACE_CLEAN"
    }
  ],
  "attestation": {
    "lead_system": "Yerly",
    "reviewed_by": "Yerly",
    "status": "APPROVED_FOR_UAT_RELEASE"
  }
}
```

---

## 4. Alur Pembuatan Checksum & Penguncian Paket

```mermaid
flowchart TD
    COLL["1. Kumpulkan Screenshot & Log Eksekusi"] --> SANIT["2. Sanitasi & Filter Zero PII"]
    SANIT --> HASH["3. Hitung SHA-256 Checksum Tiap Berkas<br/>(shasum -a 256 * > manifest.sha256)"]
    HASH --> JSON["4. Bangun evidence-pack.json<br/>(Tautkan Git Hash & Device Info)"]
    JSON --> LOCK["5. Lock & Set Read-Only Permission<br/>(Paket Bukti Terkunci Mutlak)"]
```

Perintah Bash untuk mengunci paket bukti:
```bash
# Generate manifest checksum otomatis
cd reports/2026-09-25_145000_UAT_SignOff/evidence
find . -type f -exec shasum -a 256 {} + > ../manifest.sha256
```

---

## 5. Checklist Delivery /vibe-qa-evidence

```markdown
[ ] Seluruh screenshot keberhasilan (resi/alert) telah terkumpul tanpa gambar buram atau hitam.
[ ] Seluruh file artefak memiliki nilai hash SHA-256 valid di manifest.sha256.
[ ] Berkas `evidence-pack.json` tervalidasi terhadap skema JSON dan mencatat commit hash Git aktif.
[ ] Laporan siap ditandatangani untuk keperluan audit internal atau rilis produksi.
```

---
*Enterprise QA Autonomous Assurance — Yerly*
