---
name: vibe-deobf
description: >-
  Master Code Deobfuscation, Reverse Engineering & Forensic Analysis Gateway.
  Use when Yerly asks to deobfuscate, decode, unpack, reverse-engineer,
  decompile, or audit obfuscated code across any language (JavaScript/TypeScript, Python, C#/.NET, Native Binaries) with automated detection.
---

# /vibe-deobf — Master Deobfuscation & Reverse Engineering Gateway

> **Mode:** Master Reverse Engineering, Forensic Deobfuscation & Unpacking Gateway  
> **Supported Targets:** JavaScript/TypeScript, Python (.pyc/PyInstaller), C#/.NET, Native Binaries  
> **Enterprise Standard:** Forensic Evidence Preservation & Semantic Source Reconstruction  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-deobf`

---

## 1. Visi & Filosofi Rekayasa Balik Forensik (Reverse Engineering)

Menganalisis kode yang diobfuskasi, script malware yang diproteksi, atau binary legasi tanpa source code membutuhkan ketelitian forensik tingkat tinggi.

`/vibe-deobf` adalah pintu gerbang master rekayasa balik Yerly yang **mendeteksi jenis proteksi dan format biner secara otomatis, membongkar kemasan (*unpacking*), meratakan kembali kontrol alur percabangan (*AST deflattening*), mendekripsi string tersandi, dan merekonstruksi kode sumber menjadi bersih, berstruktur, dan mudah dipahami**.

```
┌─────────────────────────────────────────────────────────────┐
│                   DEOBFUSCATION AXIOM                       │
│  "Obfuscation adds noise and complexity; deobfuscation is   │
│   the mathematical process of peeling away layered noise."  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Deteksi Otomatis Format & Matriks Perutean

`/vibe-deobf` menganalisis header berkas, entropi byte, dan pola kode untuk mengalihkan ke sub-modul forensik yang tepat:

```mermaid
flowchart TD
    INPUT["Obfuscated File / Binary Artifact"] --> DETECT{"Deteksi Format & Packing"}
    
    DETECT -- "Pola _0x, JS Minified, Eval" --> JS["/vibe-deobf-js<br/>(AST Deflattening, String Array Decoder)"]
    DETECT -- ".pyc, PyInstaller, Marshal" --> PY["/vibe-deobf-py<br/>(pyinstxtractor, pycdc, Opcode Analysis)"]
    DETECT -- ".NET DLL/EXE, ConfuserEx" --> CS["/vibe-deobf-cs<br/>(de4dot, ILSpy Decompiler, CIL Cleaner)"]
    DETECT -- "ELF, Mach-O, PE, Stripped Go" --> NAT["/vibe-deobf-native<br/>(Ghidra Triage, pclntab Recovery, IDA)"]
```

| Tipe Masukan | Sub-Spesialis Deobf | Teknik Pemulihan Utama |
| :--- | :--- | :--- |
| **JS / TS Obf** | [`vibe-deobf-js`](../vibe-deobf-js/SKILL.md) | Decode rotasi string array, evaluasi constant folding, deflattening switch-case. |
| **Python Bytecode** | [`vibe-deobf-py`](../vibe-deobf-py/SKILL.md) | Ekstraksi PyInstaller archive (`pyinstxtractor`), dekompilasi `.pyc` via `pycdc` / `uncompyle6`. |
| **C# / .NET Binary** | [`vibe-deobf-cs`](../vibe-deobf-cs/SKILL.md) | Unpacking via `de4dot`, dekompilasi CIL ke C# bersih via ILSpy / dnSpy. |
| **Native Executable** | [`vibe-deobf-native`](../vibe-deobf-native/SKILL.md) | Rekonstruksi simbol Go via `pclntab`, dekompilasi Ghidra headless, de-mangle simbol C++/Rust. |

---

## 3. Protokol Dekonstruksi Forensik 5-Tahap

```mermaid
flowchart LR
    S1["1. Fingerprinting & Entropy<br/>(Deteksi Packer: UPX, PyInstaller)"] --> S2["2. Unpacking & Extraction<br/>(Bongkar Payload ke Sandbox)"]
    S2 --> S3["3. AST & String Decoding<br/>(Pecahkan Cipher Array & Constants)"]
    S3 --> S4["4. Control Flow Deflattening<br/>(Kembalikan Linear if/else)"]
    S4 --> S5["5. Semantic Renaming<br/>(Ubah _0x4f1a ke Nama Bisnis)"]
```

1. **Fingerprinting & Entropi**: Periksa header biner, deteksi apakah ada packer (UPX, PyInstaller, ConfuserEx), dan hitung skor entropi Shannon.
2. **Unpacking & Extraction**: Ekstrak payload inti ke folder sandbox terisolasi tanpa mengeksekusi payload berbahaya secara sembrono.
3. **AST & String Decoding**: Jalankan simulasi in-memory untuk memecahkan array string terenkripsi dan mengganti pemanggilan fungsi getter dengan nilai teks aslinya.
4. **Control Flow Deflattening**: Bongkar state machine switch-case buatan dan kembalikan struktur logika percabangan if-else normal.
5. **Semantic Renaming**: Analisis penggunaan variabel dan berikan nama variabel bermakna (*meaningful semantic naming*) berdasarkan domain fungsinya.

---

## 4. Parameter Eksekusi CLI

```bash
# Deobfuskasi file otomatis
/vibe-deobf malicious_script.js --out=clean_script.js

# Ekstraksi dan dekompilasi executable Python
/vibe-deobf sample.exe --target=python --extract-all

# Deobfuskasi menyeluruh pada direktori
/vibe-deobf ./obfuscated_bundle/ --rename-symbols
```

---

## 5. Checklist Delivery /vibe-deobf

```markdown
[ ] Tipe proteksi dan packer teridentifikasi dengan tepat.
[ ] String literal terenkripsi berhasil dipecahkan dan dipulihkan.
[ ] Kontrol alur yang diratakan (flattened) berhasil dinormalkan kembali.
[ ] Identifier yang diacak (_0x..) telah diganti dengan nama variabel yang mudah dibaca.
[ ] Laporan forensik hasil deobfuskasi disajikan lengkap ke Yerly.
```

---
*Enterprise Forensic Deobfuscation Assurance — Yerly*
