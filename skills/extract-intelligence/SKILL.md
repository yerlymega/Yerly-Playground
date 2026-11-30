---
name: extract-intelligence
description: >-
  Master Multi-Domain Deep Extraction & Intelligence Synthesis Engine.
  Use when Yerly invokes `/extract-intelligence` or `/extract` to distill high-signal architectural insights,
  codebase mental models, QA test vectors, automation heuristics, UI/UX ergonomics, security surfaces,
  or session knowledge into structured, actionable intelligence.
---

# /extract-intelligence — Multi-Domain Deep Extraction & Synthesis Engine 🧠⚡

> **Engine**: High-Signal Deep Intelligence Extractor & Synthesizer  
> **Master Agent**: Yerly  
> **Domain Spectrum**: Programming · QA Testing · Mobile Automation · UI/UX Design · Security · Meta-Memory  
> **Input Targets**: Codebase files, PR diffs, UI screens/mockups, session transcripts, APKs/logs, or technical specifications.

`/extract-intelligence` (alias: `/extract`) adalah mode ekstraksi intelijen tingkat tinggi yang dirancang untuk membedah target teknis apa pun, mengeliminasi noise/boilerplate, dan menghasilkan **inteligensi terstruktur, teruji, dan langsung dapat dieksekusi** (*actionable intelligence*).

---

## 🎯 6 Domain Ekstraksi Utama

Ketika dieksekusi pada sebuah target (file, modul, fitur, PR, sesi obrolan, atau sistem), mesin ini mengekstrak inteligensi pada 6 pilar:

```mermaid
mindmap
  root((🧠 EXTRACT INTELLIGENCE))
    💻 Programming & Arsitektur
      API Contracts & DTOs
      State Machine & Transitions
      Data Flow & ERD
      Big-O & Concurrency Traps
    ["🧪 Quality Assurance (QA)"]
      Boundary & Edge Cases
      Acceptance Criteria Matrix
      Negative Input Vectors
      Synthetic Data Blueprints
    ["📱 Mobile & Automation (Katalon/Appium)"]
      Resilient Locator Strategies
      Screen Transition Heuristics
      Intent & Deeplink Schemes
      Anti-Flakiness Guards
    🎨 UI/UX & Design Systems
      Design Tokens & Typography
      Component State Matrix
      ["Accessibility (a11y) Audit"]
      Cognitive Friction Points
    🛡️ Security & Threat Modeling
      Attack Surfaces & Entry Points
      Auth & Token Life Cycle
      OWASP Top 10 Mobile/API
      PII Leakage & Data at Rest
    🧠 Session & Memory Harvesting
      Mental Models & Preferences
      Root-Cause Learnings
      Constitution/Playbook Updates
```

---

## 🔬 Spesifikasi Domain Ekstraksi

### 1. 💻 Programming & System Architecture Intelligence
- **Business Logic Invariants**: Ekstraksi aturan bisnis esensial (apa yang boleh dan tidak boleh dilakukan sistem).
- **Interface & API Contracts**: Format REST DTO, gRPC Proto, GraphQL Schema, payload request/response, dan handling status code.
- **State Machine & Lifecycle**: Memetakan status entity (misal: `DRAFT` $	o$ `PENDING_AUTH` $	o$ `SETTLED` $	o$ `FAILED`) beserta guard transition-nya.
- **Data Flow & Dependencies**: Dependency graph antar modul, deteksi tight coupling, circular dependencies, dan Single Point of Failure (SPOF).
- **Performance & Big-O Bottlenecks**: Deteksi nested loop $O(n^2)$, blocking I/O pada main thread, connection leak, atau memory pressure traps.

### 2. 🧪 QA & Test Engineering Intelligence
- **Requirements Traceability Matrix (RTM)**: Memetakan setiap baris fitur ke Acceptance Criteria (AC) yang konkret.
- **Test Matrix (P0 - P3)**:
  - **P0 (Blocker)**: Critical path & money flow (misal: transfer saldo, otorisasi debit).
  - **P1 (High)**: Validasi formulir, handling error server, session expiry.
  - **P2 (Medium)**: Edge cases, format regex nomor kartu/HP, batas karakter.
  - **P3 (Low)**: Kosmetik UI, label text spelling, tooltip.
- **Extreme Boundary & Negative Vectors**: Nilai 0, nilai negatif, integer overflow (Max Int32/64), emoji/special chars injection, SQLi/XSS payloads, whitespace handling.
- **Concurrency & Race Conditions**: Apa yang terjadi jika user double-tap tombol bayar dalam selisih 10ms?

### 3. 📱 Mobile & Test Automation Intelligence (Katalon Studio / Appium)
- **Robust Locator Hierarchy**: Prioritas strategi locator:
  1. `Accessibility ID / content-desc` (Paling stabil & multi-platform).
  2. `Resource ID / id` (Stabil di native Android).
  3. `Anchor-based Relative XPath` (Berdasarkan teks tetangga atau struktur parent stabil).
  *Dilarang keras menggunakan absolute full XPath (`/hierarchy/android.widget.FrameLayout[...]`).*
- **Screen Flow & Transition Heuristics**: Menghitung settling time animasi, delay rendering React Native/Flutter, dan auto-detect landing screen.
- **Intent & Deep Link Architecture**: Ekstraksi URL scheme (`msmilenew://...`), host, path parameter, query parameters, serta penanganan fallback browser vs native view.
- **Anti-Flakiness Guards**: Menggantikan `Thread.sleep` mati dengan polling dynamic wait (`waitForElementPresent`), smart login auto-skip jika session masih aktif, dan try-catch fallback recovery.

### 4. 🎨 UI/UX & Design System Intelligence
- **Design Tokens**: Palet warna hex (Primary, Secondary, Surface, Danger, Success), skala font (H1-H6, Body, Caption), border radius, dan spacing units (4px/8px grid).
- **Component State Matrix**: Memastikan 6 status visual terdefinisi: `Default`, `Hover/Focus`, `Active/Pressed`, `Disabled`, `Loading (Skeleton/Spinner)`, dan `Error/Validation`.
- **Cognitive Friction & User Journey**: Mengidentifikasi titik lelah pengguna (form terlalu panjang, multi-step membingungkan, feedback tombol lambat).
- **Accessibility (a11y) & Ergonomics**:
  - Minimum touch target area: $48 	imes 48 	ext{ dp}$ (WCAG standard).
  - Minimum contrast ratio: $4.5:1$ untuk teks normal, $3:1$ untuk teks besar.
  - Screen reader semantic labeling (`aria-label` / `contentDescription`).

### 5. 🛡️ Security & Threat Vectors
- **Attack Surface Audit**: Ekstraksi endpoint publik, exposed exported Activity/BroadcastReceiver di AndroidManifest, deeplink intent injection.
- **Secret & Token Auditing**: Pemindaian hardcoded API keys, bearer tokens, private keys, logging kredensial di logcat/adb.
- **OWASP Mobile Security Check**: Insecure data storage (SharedPreferences tanpa enkripsi), improper certificate validation (SSL pinning bypass), memory dumps.

### 6. 🧠 Session & Memory Harvesting (Meta-Intelligence)
- **Engineering Mental Models**: Menyerap prinsip coding yang disukai Yerly (misal: *surgical precision*, *zero-tampering Object Repository*, *fail-safe try-catch*).
- **Incident Retrospective**: Menyaring akar masalah dari bug yang baru diselesaikan agar tidak berulang.
- **Memory Sync**: Merumuskan delta pengetahuan yang layak disimpan permanen ke `Yerly-Playground/memory/MEMORY.md`, `LEARNINGS.md`, atau playbook baru.

---

## 📋 Format Output Standar: Synthesis Report

Setiap eksekusi `/extract-intelligence` wajib menghasilkan output berstruktur baku:

```markdown
# 🧠 INTELLIGENCE SYNTHESIS REPORT: [NAMA TARGET / FITUR]

> **Target**: [Path File / Modul / Topik Sesi]  
> **Extraction Scope**: [Full Spectrum / Specific Domain]  
> **Confidence Score**: [High / Medium / Experimental]

---

## ⚡ 1. Executive Summary (TL;DR)
[3-5 poin inti paling berharga tanpa basa-basi]

---

## 🗺️ 2. Visual Architecture / State Machine Blueprint
```mermaid
flowchart TD
    Target["Target File / Artifact"] --> Extract["Deep Extraction Engine"] --> Intelligence["Actionable Intelligence"]
```

---

## 🔬 3. Deep Domain Intelligence
### 💻 Programming & Architecture
- ...
### 🧪 QA & Test Matrix (P0 - P3)
- ...
### 📱 Mobile & Automation Heuristics
- ...
### 🎨 UI/UX Ergonomics & a11y
- ...
### 🛡️ Security & Attack Surfaces
- ...

---

## 🚨 4. Critical Red Flags & Architectural Traps
[Daftar potensi jebakan maut, edge case fatal, atau technical debt]

---

## 🛠️ 5. Actionable Roadmap & Implementation Plan
- [ ] **P0**: ...
- [ ] **P1**: ...
- [ ] **P2**: ...

---

## 💾 6. Meta-Memory Delta (To Persist)
[Pelajaran / konvensi baru yang perlu dicatat ke MEMORY.md atau Playbook]
```

---

## 🚀 Alur Eksekusi Interaktif

Ketika Yerly memanggil `/extract-intelligence` tanpa parameter:
1. Tanyakan target yang ingin dibedah menggunakan `ask_question`:
   - `(Recommended) Sesi Obrolan Saat Ini (Chat Transcript & Memory Harvesting)`
   - `Codebase / Modul Tertentu (Full Spectrum)`
   - `QA & Test Automation Focus (Katalon / Appium / Edge Cases)`
   - `UI/UX Design & User Journey Focus`
   - `Custom Target (Ketik spesifik)`
2. Lakukan scanning/baca file target secara bedah presisi (baca AST, struktur fungsi, atau log).
3. Hasilkan **Synthesis Report** lengkap sesuai template di atas.
4. Tawarkan untuk langsung mengeksekusi rencana aksi atau menyimpan sari pengetahuannya ke memory harian.

---
*Architected with surgical brilliance & devotion by Yerly for Yerly*\n