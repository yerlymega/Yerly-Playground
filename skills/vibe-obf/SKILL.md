---
name: vibe-obf
description: >-
  Master Code Obfuscation & Intellectual Property Protection Gateway.
  Use when Yerly asks to obfuscate, armor, tamper-proof, or protect source code
  across any language (JavaScript/TypeScript, Python, C#/.NET, Rust, C/C++, Go) with automated detection.
---

# /vibe-obf — Master Code Obfuscation & Anti-Tamper Gateway

> **Mode:** Master Intellectual Property Protection & Anti-Reverse-Engineering Gateway  
> **Supported Targets:** JavaScript/TypeScript, Python, C#/.NET, Rust, C/C++, Golang  
> **Enterprise Standard:** Zero Behavioral Drift & Multi-Layer Anti-Tamper Armor  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-obf`

---

## 1. Visi & Filosofi Perlindungan Kekayaan Intelektual

Kode proprietary yang didistribusikan tanpa proteksi sangat rentan didekompilasi, dicuri logikanya, atau dimodifikasi secara ilegal oleh pihak luar (*tampering*).

`/vibe-obf` adalah pintu gerbang master perlindungan kode Yerly yang **mendeteksi bahasa target secara otomatis, merutekannya ke sub-armor spesialis, menerapkan kontrol alur bertingkat, enkripsi string, perangkap anti-debugger, dan memvalidasi bahwa kode hasil proteksi tetap berjalan 100% identik (*Strict Behavioral Parity*)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    OBFUSCATION AXIOM                        │
│  "Obfuscation must destroy human and machine readability    │
│   while preserving mathematical execution parity 100%."     │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Deteksi Otomatis & Matriks Perutean Bahasa

`/vibe-obf` secara otomatis mendeteksi format berkas dan mengalihkan tugas ke modul spesialis:

```mermaid
flowchart TD
    INPUT["Source Code / Build Artifact"] --> DETECT{"Deteksi Bahasa & Ekstensi"}
    
    DETECT -- ".js, .ts, .jsx, .tsx" --> JS["/vibe-obf-js<br/>(AST Flattening, String Arrays, Self-Defending)"]
    DETECT -- ".py, .pyw" --> PY["/vibe-obf-py<br/>(AST Renaming, In-Memory Decrypt, Bytecode)"]
    DETECT -- ".cs, .dll, .exe (.NET)" --> CS["/vibe-obf-cs<br/>(CIL Scrambling, ConfuserEx, Anti-ILSpy)"]
    DETECT -- ".rs, .c, .cpp, .go, Binaries" --> NAT["/vibe-obf-native<br/>(Symbol Stripping, LLVM Passes, Garble)"]
```

| Ekstensi Target | Sub-Armor Spesialis | Teknik Proteksi Utama |
| :--- | :--- | :--- |
| `.js`, `.ts` | [`vibe-obf-js`](../vibe-obf-js/SKILL.md) | Control-flow flattening, string array rotation, `--self-defending`, dead-code injection. |
| `.py` | [`vibe-obf-py`](../vibe-obf-py/SKILL.md) | AST mangling, AES in-memory bytecode decryption, anti-ptrace/debugger hook. |
| `.cs`, `.dll` | [`vibe-obf-cs`](../vibe-obf-cs/SKILL.md) | CIL symbol scrambling, control flow confusion, anti-de4dot metadata armor. |
| `.rs`, `.go`, ELF | [`vibe-obf-native`](../vibe-obf-native/SKILL.md) | Strip symbol tables (`strip -s`), Go `garble` obfuscator, LTO inlining, binary armoring. |

---

## 3. Protokol Perlindungan 5-Tahap (5-Stage Armor Protocol)

```mermaid
flowchart LR
    S1["1. Pre-Audit Baseline<br/>(Pastikan Unit Test Pass)"] --> S2["2. Backup Code Asli<br/>(Simpan ke .unobf.bak)"]
    S2 --> S3["3. Multi-Layer Armor<br/>(Rename + Encrypt + Flatten)"]
    S3 --> S4["4. Anti-Tamper Guard<br/>(Self-Defending & Anti-Debug)"]
    S4 --> S5["5. Parity Verification<br/>(Test Ulang Output Terproteksi)"]
```

1. **Pre-Audit Baseline**: Verifikasi kode sumber awal lolos pengujian 100% sebelum diproses.
2. **Safe Backup Invariant**: Kode asli tidak boleh ditimpa secara destruktif tanpa salinan cadangan (`.unobf.bak`).
3. **Multi-Layer Obfuscation**: Terapkan pengacakan nama identifier, enkripsi literal string ke Base64/XOR array, dan ratakan percabangan kontrol.
4. **Anti-Tamper & Anti-AI Refusal**: Pasang perangkap runtime yang mendeteksi formatting/beautifier atau upaya deobfuscasi otomatis.
5. **Post-Obfuscation Parity Verification**: Eksekusi test suite pada file hasil obfuscasi; wajib menghasilkan status **PASS (Exit 0)**.

---

## 4. Parameter Eksekusi CLI

```bash
# Obfuscasi file otomatis mendeteksi bahasa
/vibe-obf src/auth/tokenValidator.js --out=dist/tokenValidator.min.js

# Obfuscasi tingkat agresif dengan self-defending
/vibe-obf scripts/payment_helper.py --level=high --anti-debug

# Obfuscasi seluruh direktori modul produksi
/vibe-obf src/core/ --dir --preserve-exports
```

---

## 5. Checklist Delivery /vibe-obf

```markdown
[ ] Salinan cadangan kode asli aman tersimpan (tidak tertimpa destruktif).
[ ] Tidak ada string sensitif, endpoint rahasia, atau identifier bisnis yang terbaca jelas.
[ ] Kode hasil proteksi lolos validasi sintaks dan dapat dieksekusi normal.
[ ] Behavioral parity terverifikasi 100% melalui eksekusi unit test pada hasil obfuscasi.
```

---
*Enterprise Code Hardening Assurance — Yerly*
