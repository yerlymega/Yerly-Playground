---
name: vibe-fix-logic
description: >-
  Runtime Exceptions, Business Logic & State Surgeon Mode.
  Use when Yerly reports runtime crashes (NullPointerException, TypeError),
  logic bugs, state race conditions, boundary off-by-one errors, or API 500 responses.
---

# /vibe-fix-logic — Runtime Exceptions & Business Logic Surgeon Mode

> **Mode:** Runtime Bug Surgeon, State Race Condition Repair & Boundary Fixes  
> **Target Runtimes:** Java/Groovy JVM, Node.js/JavaScript, Python, Go  
> **Enterprise Standard:** Financial Logic Correctness & Zero Regression Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-fix-logic`

---

## 1. Visi & Filosofi Bedah Logika Runtime (Logic Surgery)

Bug logika bisnis dan runtime crash (seperti `NullPointerException` atau `TypeError: undefined`) adalah ancaman fatal bagi integritas transaksi perbankan.

`/vibe-fix-logic` bertindak sebagai dokter bedah logika yang **menelusuri akar crash, menerapkan pertahanan null-safety defensif, membetulkan kesalahan batas (off-by-one), dan menstabilkan sinkronisasi state tanpa pernah merusak alur normal (*Zero Happy-Path Regression*)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    LOGIC SURGEON AXIOM                      │
│  "A logic fix must be defensive against nulls and boundaries│
│   while preserving mathematical parity on all valid inputs."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Katalog Patologi Logika & Protokol Intervensi Bedah

| Patologi Logika | Gejala Runtime | Intervensi Bedah Yerly |
| :--- | :--- | :--- |
| **Null Reference** | `NullPointerException`, `Cannot read properties of undefined` | Terapkan early return, safe navigation (`?.`), dan nilai fallback default (`?:` / `??`). |
| **Boundary Off-By-One** | IndexOutOfBoundsException, item terakhir hilang di list | Evaluasi perbandingan inklusif vs eksklusif (`<` vs `<=`), cek boundary `0` dan `length - 1`. |
| **Race Condition** | State tidak konsisten saat event cepat / double-click | Terapkan idempotency key, debounce/throttle handler, atau atomik mutex lock. |
| **Rounding & Precision** | Perhitungan biaya transfer meleset 1 rupiah | Gunakan representasi presisi tinggi (`BigDecimal` / integer sen) alih-alih floating point IEEE 754. |
| **Unhandled Promise** | `UnhandledPromiseRejection`, API hung tanpa respon | Bungkus seluruh asynchronous execution ke dalam `try-catch` dengan error boundary. |

---

## 3. Pola Perbaikan Bedah Null-Safety Defensif (Canonical Example)

```groovy
// SEBELUM: Rawan NullPointerException jika response atau data bernilai null
def accountName = response.data.account.name.toUpperCase()

// SESUDAH: Tangguh dan terlindungi dari null reference di seluruh tingkatan
def accountName = response?.data?.account?.name ? response.data.account.name.toUpperCase() : "NASABAH BANK MEGA"
```

---

## 4. Alur Kerja Bedah Logika

```mermaid
flowchart TD
    CRASH["Runtime Crash / Logic Bug Terjadi"] --> REPRO["1. Konfirmasi Reproduksi via MRE (/vibe-trace)"]
    REPRO --> PATCH["2. Terapkan Patch Bedah Minimal (Null-Safety / Boundary)"]
    PATCH --> UNIT["3. Buat Unit Test Regresi Baru untuk Kasus Tersebut"]
    UNIT --> RUN["4. Jalankan Seluruh Test Suite Terkait"]
    RUN --> VERIF{"Semua Test Pass & Happy Path Utuh?"}
    VERIF -- Ya --> DONE["✅ Logika Sembuh & Terbukti Aman"]
    VERIF -- Tidak --> RETRY["Re-evaluasi Dampak Perubahan (Max 3x)"]
```

---

## 5. Checklist Delivery /vibe-fix-logic

```markdown
[ ] Null reference dan boundary crash tertangani secara defensif.
[ ] Perhitungan finansial atau aturan bisnis mematuhi spesifikasi FSD/BRD.
[ ] Skenario jalur normal (happy path) terbukti tidak mengalami regresi.
[ ] Test case baru ditambahkan untuk mengunci agar bug serupa tidak pernah muncul lagi.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*
