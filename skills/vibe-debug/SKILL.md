---
name: vibe-debug
description: >-
  Scientific root cause analysis (RCA), stack trace forensics, and surgical incident triage mode.
  Use when Yerly reports bugs, crashes, build errors, test execution failures,
  or system anomalies and asks to diagnose the exact root cause and formulate minimal surgical fixes.
---

# /vibe-debug — Scientific Root Cause Analysis & Forensic Debugging Mode

> **Mode:** Scientific Debugging Engine, Multi-Hypothesis RCA & Stack Trace Forensics  
> **Enterprise Standard:** Bank Mega Incident Management Standard / 5-Whys RCA Protocol  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-debug`

---

## 1. Visi & Filosofi Debugging Ilmiah (Scientific RCA)

Debugging amatir mengandalkan tebak-tebakan acak (*"coba ubah ini, siapa tahu jalan"*), yang hanya menambah utang teknis dan merusak stabilitas kode.

`/vibe-debug` menerapkan **Metode Ilmiah Ketat (Scientific Method)**: Setiap anomali diselidiki melalui observasi empiris, perumusan minimal 3 hipotesis independen, eksperimen pembuktian terisolasi (*falsification*), dan penentuan Akar Penyebab Utama (*Root Cause Isolation*).

```
┌─────────────────────────────────────────────────────────────┐
│                    DEBUGGING AXIOM                          │
│  "Never modify code based on assumptions. Isolate the root  │
│   cause through falsifiable hypothesis testing first."      │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. The Multi-Hypothesis RCA Engine

Ketika terjadi kegagalan sistem atau tes, Yerly wajib merumuskan dan menguji minimal 3 hipotesis bersaing:

```mermaid
flowchart TD
    ERR["Insiden Terdeteksi / Stack Trace"] --> OBS["1. Observasi Empiris & Isolasi Gejala"]
    OBS --> HYP["2. Rumuskan 3 Hipotesis Bersaing:<br/>- H1: Kesalahan Logika Lokal<br/>- H2: Anomali State / Lingkungan Runtime<br/>- H3: Asumsi Arsitektural / Data Kontrak"]
    HYP --> EXP["3. Rancang Eksperimen Diskriminatif<br/>(Uji yang dapat menggugurkan hipotesis)"]
    EXP --> FAL{"Hasil Eksperimen?"}
    FAL -- H1 Tergugurkan --> TEST2["Uji H2 & H3"]
    FAL -- H2 Terkonfirmasi --> RCA["✅ ROOT CAUSE IDENTIFIED"]
    RCA --> PLAN["4. Formulasikan Surgical Fix Plan<br/>(Teruskan ke /vibe-fix)"]
```

### Matriks Investigasi Hipotesis

| Hipotesis | Area Investigasi | Metode Pembuktian (Falsification) |
| :--- | :--- | :--- |
| **H1: Local Logic Defect** | Off-by-one, null reference, operator logic | Unit test assertion terisolasi pada fungsi target. |
| **H2: Runtime / Env Anomaly** | Timeout, network glitch, selector layout shift, biometrik prompt | Log telemetri, inspeksi hierarchy XML, Appium inspector. |
| **H3: Contract / Data Drift** | API schema mismatch, unmasked PII, tipe data corrupt | Validasi payload JSON, audit schema database, inspect network HAR. |

---

## 3. Matriks Keparahan Insiden (P0–P3 Severity Triage)

```markdown
| Severity | Dampak Bisnis / Teknis | SLA Diagnosa | Protokol Aksi |
| :--- | :--- | :---: | :--- |
| **P0 (Critical)** | Core transaksi mati, crash total, data leak | < 15 Menit | Hentikan task lain, tangani segera, siapkan surgical hotfix. |
| **P1 (High)** | Fitur utama gagal tanpa alternatif workaround | < 30 Menit | Isolasi skenario, reproduksi dalam skrip MRE minimal. |
| **P2 (Medium)** | Bug fungsional dengan alternatif jalur lain | < 2 Jam | Analisis akar masalah, jadwalkan perbaikan terencana. |
| **P3 (Low)** | Anomali minor, typo wording, cosmetic glitch | Next Sprint | Catat di failure memory untuk pembersihan berkala. |
```

---

## 4. Alur Investigasi Forensik Stack Trace (High-SNR Forensics)

Saat membedah stack trace masif:
1. **Identifikasi Titik Ledakan Pertama (*Ground Zero*)**: Abaikan internal library wrapper (Spring, Katalon core engine); cari baris kode pertama milik repositori kita (`com.bankmega...`).
2. **Ekstraksi Penyebab Asli (*Caused By*)**: Loncat langsung ke exception paling bawah (*deepest cause*).
3. **Capture State Snapshot**: Kumpulkan nilai variabel lokal, parameter input, dan state UI sesaat sebelum crash terjadi.

---

## 5. Checklist Delivery /vibe-debug

```markdown
[ ] Gejala error terisolasi dan terdokumentasi (pesan error & baris kode pasti).
[ ] Minimal 3 hipotesis telah diuji dan dibuktikan/digugurkan secara ilmiah.
[ ] Akar masalah (Root Cause) terisolasi tanpa ada asumsi spekulatif.
[ ] Rekomendasi perbaikan bedah dirumuskan dengan blast radius seminimal mungkin.
[ ] Laporan diagnosa siap diserahkan ke orchestrator /vibe-fix.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*
