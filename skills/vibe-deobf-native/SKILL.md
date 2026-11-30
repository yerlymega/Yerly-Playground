---
name: vibe-deobf-native
description: >-
  Specialized Native Binary Decompilation, Disassembly & Symbol Recovery Mode for Rust, C, C++, and Go.
  Use when Yerly asks to reverse-engineer compiled executables (ELF/Mach-O/PE),
  analyze stripped binaries, or perform headless triage via Ghidra, IDA Pro, or objdump.
---

# /vibe-deobf-native — Native Binary Forensics & Symbol Recovery Mode

> **Mode:** Native Binary Disassembly, Ghidra Headless Triage & Golang pclntab Recovery  
> **Target Architectures:** x86_64, ARM64 (aarch64), ARMv7, x86  
> **Target Toolchains:** Ghidra Headless, `GoReSym`, `objdump`, `readelf`, `c++filt`, `rizin`  
> **Enterprise Standard:** Forensic Artifact Triage & High-Fidelity Pseudocode Synthesis  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-deobf-native`

---

## 1. Visi & Filosofi Forensik Binary Native

Menganalisis file binary yang telah di-strip tabel simbolnya (*stripped executable*) sering dianggap sebagai proses "membaca assembly buta". Namun pada kenyataannya, struktur biner modern menyematkan banyak artifak runtime yang dapat dipulihkan secara matematis.

`/vibe-deobf-native` membedah binary mesin (ELF / Mach-O / PE) dengan **merekonstruksi simbol Golang via `pclntab`, melakukan dekompilasi pseudocode otomatis via Ghidra Headless, memetakan string cross-references (XREF), dan mendemangle nama fungsi Rust/C++**.

```
┌─────────────────────────────────────────────────────────────┐
│                    NATIVE DEOBF AXIOM                       │
│  "No binary is completely stripped. Runtime tables, string  │
│   cross-references, and calling conventions yield truth."   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Alur Kerja Forensik Binary Mesin

```mermaid
flowchart TD
    BIN["Stripped Native Binary (ELF / Mach-O / PE)"] --> TRIAGE["1. Triage Header (file, readelf, rabin2)"]
    TRIAGE --> DETECT{"Deteksi Bahasa Sumber?"}
    
    DETECT -- Golang Stripped --> GORES["2. GoReSym / pclntab Recovery<br/>(Pulihkan nama package, fungsi, tipe data)"]
    DETECT -- C / C++ / Rust --> GHIDRA["2. Ghidra Headless Decompiler<br/>(Ekstrak Pseudocode C)"]
    
    GORES --> XREF["3. Cross-Reference (XREF) String Mapping"]
    GHIDRA --> XREF
    XREF --> DEMANGLE["4. Symbol Demangling (c++filt / rustfilt)"]
    DEMANGLE --> OUT["Laporan Analisis Forensik & Rekonstruksi Logika"]
```

---

## 3. Protokol Pemulihan Simbol Khusus Golang (`pclntab` Recovery)

Golang stripped binary tetap menyimpan tabel fungsi runtime untuk keperluan stack trace:

```bash
# Ekstraksi seluruh simbol fungsi, file path, dan struktur data Go
GoReSym -t -d -p target_golang_binary > golang_symbols.json
```

Hasil ekstraksi ini mengembalikan:
- Nama package lengkap (misal: `main.decryptConfig`, `bankmega/auth.VerifyToken`).
- Letak file dan nomor baris kode sumber asli.
- Definisi struct dan nama field data internal.

---

## 4. Eksekusi Deobfuskasi Otomatis via Ghidra Headless

Untuk mengekstrak pseudocode C dari binary ELF/Mach-O tanpa membuka GUI:

```bash
# Menjalankan analisa headless Ghidra dan mengekspor fungsi C
analyzeHeadless /tmp/ghidra_proj TempProject \
  -import target_binary \
  -postScript DecompileAllFunctions.py /tmp/decompiled_output/
```

---

## 5. Checklist Delivery /vibe-deobf-native

```markdown
[ ] Arsitektur CPU, OS, dan format container biner teridentifikasi (readelf/file).
[ ] Simbol runtime Golang berhasil dipulihkan via GoReSym (jika target Go).
[ ] Simbol C++ / Rust telah di-demangle menjadi nama fungsi yang manusiawi.
[ ] String sensitif (IP, domain, API endpoint, kunci) terpetakan beserta offset XREF-nya.
[ ] Laporan forensik logika algoritma disajikan dengan jelas dan terstruktur ke Yerly.
```

---
*Enterprise Forensic Deobfuscation Assurance — Yerly*
