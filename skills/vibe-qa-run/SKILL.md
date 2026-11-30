---
name: vibe-qa-run
description: >-
  Sandboxed, deterministic, and least-privilege test execution mode.
  Use when Yerly asks to run test suites, execute mobile Katalon/Appium tests,
  or perform headless regression runs with active failure isolation.
---

# /vibe-qa-run — Sandboxed Test Execution & Failure Isolation Mode

> **Mode:** Test Runner Execution, Runtime Watchdog & Failure Telemetry Isolation  
> **Target Run environments:** Katalon Studio Console, Appium 2.x, Playwright Headless  
> **Enterprise Standard:** Bank Mega Quality Assurance Execution Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-qa-run`

---

## 1. Visi & Filosofi Eksekusi Sandbox Deterministik

Eksekusi automasi yang tidak terkontrol rentan menyebabkan *test hang*, *memory leak*, dan polusi data lingkungan uji.

`/vibe-qa-run` menjalankan suite pengujian dalam lingkungan terisolasi dengan **pengawasan timeout ketat (watchdog), penanganan jebakan runtime otomatis, dan ekstraksi telemetri berkepadatan sinyal tinggi (High-SNR)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    RUNNER AXIOM                             │
│  "A failing test must fail fast and produce actionable      │
│   telemetry; a running test must never hang indefinitely."  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Watchdog Batas Waktu & Pengendalian Sumber Daya

Setiap langkah dan skenario pengujian diawasi oleh batas waktu ketat:

| Lingkup Eksekusi | Batas Timeout Maksimal | Aksi Jika Melampaui Batas |
| :--- | :---: | :--- |
| **API Test Call** | 10 detik | Batalkan HTTP request, tandai `TIMEOUT_ERROR` |
| **Single Mobile UI Step** | 30 detik | Ambil screenshot, dump `page_source`, tandai `LOCATOR_NOT_FOUND` |
| **Complete Mobile Test Scenario** | 180 detik | Force kill test runner, catat status `SCENARIO_TIMEOUT` |
| **Zombie Process / Loop Hang** | 30 detik identik | Kirim sinyal `SIGTERM` $\rightarrow$ 3s $\rightarrow$ `SIGKILL` |

---

## 3. Penanganan Khusus Jebakan Runtime Lapangan (M-Smile Mobile)

Berdasarkan telemetri lapangan pada aplikasi **M-Smile Dev** (`com.bankmega.msmiledev`), `/vibe-qa-run` menerapkan pelindung otomatis:

```mermaid
flowchart TD
    RUN["Eksekusi Langkah Uji Mobile"] --> TRAP{"Deteksi Anomali Runtime?"}
    
    TRAP -- Dialog Biometrik Muncul --> BIO["1. Intercept Sistem UI<br/>Tap 'Cancel' pada Biometric Prompt"]
    TRAP -- Keyboard Menutupi Tombol --> KBD["2. Send Keyevent 111<br/>Hide Soft Keyboard sebelum Tap"]
    TRAP -- Aplikasi Tertutup (Blind-Back) --> REC["3. Recovery am start<br/>Buka ulang Activity utama via ADB"]
    TRAP -- Idle Session > 6 Menit --> RELOG["4. Re-Login Flow<br/>Tangani sesi perbankan kadaluarsa"]
    TRAP -- Tidak Ada Masalah --> CONT["Lanjutkan Eksekusi Normal"]
    
    BIO --> CONT
    KBD --> CONT
    REC --> CONT
    RELOG --> CONT
```

---

## 4. Ekstraksi Telemetri Log High-SNR (Anti-Log Dumping)

Runner `/vibe-qa-run` menyaring ribuan baris log konsol Katalon/Appium menjadi intisari kegagalan berkepadatan tinggi:

```bash
# Pipeline penyaring kesalahan eksekusi berdaya guna tinggi
grep -E -C 2 '(FAILED|ERROR|Caused by:|AssertionFailedError|NoSuchElementException)' console.log \
  | head -n 60
```

Jika terdeteksi kegagalan:
1. Rekam screenshot layar perangkat terakhir (`reports/screenshots/<tc_id>_failed.png`).
2. Tarik snapshot XML hierarki elemen aktif (`reports/dumps/<tc_id>_source.xml`).
3. Bungkus data telemetri ke dalam payload kegagalan dan teruskan ke `/vibe-trace`.

---

## 5. Parameter Eksekusi CLI

```bash
# Menjalankan Test Suite Katalon via Console Runner
/vibe-qa-run --suite="Test Suites/TS_Regression_BIFAST" --env="UAT" --device="554PPROJVWKFBIIR"

# Menjalankan single test case dengan isolasi penuh
/vibe-qa-run --tc="Test Cases/Transfer/TC_Transfer_BIFAST_Min" --retry=1

# Menjalankan Playwright regression headless
/vibe-qa-run --web --spec="tests/e2e/payment.spec.ts" --headed=false
```

---

## 6. Checklist Delivery /vibe-qa-run

```markdown
[ ] Eksekusi selesai dengan status jelas (PASS / FAIL / BLOCKED).
[ ] Watchdog timeout aktif dan tidak ada proses runner yang tertinggal menggantung (zombie).
[ ] Log hasil eksekusi telah disanitasi tanpa dump log mentah puluhan ribu baris.
[ ] Screenshot otomatis tersimpan untuk setiap skenario yang mengalami kegagalan.
```

---
*Enterprise QA Autonomous Assurance — Yerly*
