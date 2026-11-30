---
name: vibe-docs
description: >-
  Technical documentation, API reference (OpenAPI/Swagger), CHANGELOG, and Architecture Decision Record (ADR) mode.
  Use when Yerly asks to write documentation, update READMEs, record changelogs,
  generate API specs, or document architectural decisions.
---

# /vibe-docs — Technical Documentation, OpenAPI & Architecture Records Mode

> **Mode:** Technical Writer & System Documenter, API Contracts & Semantic Changelog  
> **Enterprise Standard:** Bank Mega Engineering Documentation / Keep a Changelog Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-docs`

---

## 1. Visi & Filosofi Dokumentasi Hidup (Living Documentation)

Dokumentasi yang tidak sinkron dengan kode riil adalah kebohongan yang membahayakan tim (*stale documentation is worse than no documentation*).

`/vibe-docs` menghasilkan **dokumentasi teknis berkepadatan sinyal tinggi (High-SNR), spesifikasi OpenAPI 3.1 yang presisi, Architecture Decision Record (ADR) yang melacak alasan desain, dan CHANGELOG semantik yang merekam evolusi sistem**.

```
┌─────────────────────────────────────────────────────────────┐
│                    DOCUMENTATION AXIOM                      │
│  "Documentation is living code. It must be generated from   │
│   the actual implementation truth, concise, and executable."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Format Baku Semantic Changelog (`CHANGELOG.md`)

Setiap rilis atau siklus pembaruan wajib dicatat mematuhi standar *Keep a Changelog* dan *Semantic Versioning (SemVer 2.0.0)*:

```markdown
# Changelog

All notable changes to this project will be documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.2.0] - 2026-09-25

### Added
- Integrasi modul transfer antarbank BI-FAST dengan skema biaya admin Rp 2.500.
- Companion metadata generator otomatis (`.groovy.meta`) untuk test scripts baru.

### Changed
- Standardisasi seluruh tombol dialog `ViewGroup` dari `ATTRIBUTES` ke `ACCESSIBILITY`.
- Pembaruan batas timeout langkah pengujian mobile menjadi 30 detik dinamis.

### Fixed
- Perbaikan `MissingMethodException` pada pemanggilan fiktif `KeywordUtil.logWarn`.
- Koreksi formula dinamis summary sheet `=COUNTA` pada generator Test Script UAT.

### Security
- Masking otomatis nomor rekening dummy `99000000001..` pada seluruh berkas log.
```

---

## 3. Spesifikasi Kontrak API (OpenAPI 3.1 YAML/JSON Standard)

```yaml
openapi: 3.1.0
info:
  title: Bank Mega M-Smile Transfer Service API
  version: 2.1.0
  description: API spesifikasi transaksi transfer dana antarbank BI-FAST
paths:
  /api/v2/transfer/bi-fast:
    post:
      summary: Eksekusi transfer instan BI-FAST
      security:
        - BearerAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              type: object
              required: [idempotencyKey, sourceAccount, targetAccount, amount]
              properties:
                idempotencyKey:
                  type: string
                  format: uuid
                sourceAccount:
                  type: string
                  pattern: '^[0-9]{10}$'
                targetAccount:
                  type: string
                  pattern: '^[0-9]{10,16}$'
                amount:
                  type: integer
                  minimum: 10000
                  maximum: 250000000
      responses:
        '200':
          description: Transaksi berhasil diproses
        '400':
          description: Saldo tidak mencukupi atau parameter tidak valid
```

---

## 4. Alur Kerja Dokumentasi Teknis

```mermaid
flowchart LR
    CODE["Source Code & Arsitektur Terverifikasi"] --> EXTRACT["1. Ekstraksi Struktur & Kontrak API"]
    EXTRACT --> GEN["2. Bangun Dokumen Teknis (ADR, OpenAPI, README)"]
    GEN --> SYNC["3. Update CHANGELOG.md dengan Kategori Semantik"]
    SYNC --> AUDIT["4. Validasi Tautan Berkas & Diagram Mermaid"]
    AUDIT --> COMMIT["✅ Dokumentasi Siap Diserahkan"]
```

---

## 5. Checklist Delivery /vibe-docs

```markdown
[ ] Dokumentasi memotret kode riil yang berjalan (bukan asumsi).
[ ] Berkas CHANGELOG.md diperbarui dengan format semantik baku (Added/Changed/Fixed/Security).
[ ] Diagram Mermaid tervalidasi sintaksnya tanpa error rendering.
[ ] Contoh payload API mencakup skenario sukses (200) dan skenario error (400/500).
[ ] Tautan antar-dokumen menggunakan absolute / relative path yang valid.
```

---
*Enterprise SDLC Engineering — Yerly*
