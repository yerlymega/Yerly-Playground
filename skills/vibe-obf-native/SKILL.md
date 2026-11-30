---
name: vibe-obf-native
description: >-
  Specialized Native Binary Hardening & Obfuscation Mode for Rust, C, C++, and Golang.
  Use when Yerly asks to strip symbols, obfuscate native binaries, apply LLVM passes,
  or harden compiled executables (ELF, Mach-O, PE) against Ghidra and IDA Pro.
---

# /vibe-obf-native — Native Binary Hardening & Symbol Stripping Mode

> **Mode:** Native Binary Armoring, Symbol Stripping & LLVM Obfuscation Passes  
> **Target Toolchains:** Rust (`cargo`), C/C++ (`clang`/`gcc`), Golang (`garble`), Swift  
> **Target Formats:** ELF (Linux/Android), Mach-O (macOS/iOS), PE (Windows)  
> **Enterprise Standard:** Zero Behavioral Drift & Anti-Reverse-Engineering Binary Defense  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-obf-native`

---

## 1. Visi & Filosofi Pengerasan Binary Native

Binary terkompilasi (ELF / Mach-O / PE) tanpa pengerasan masih menyimpan informasi tabel simbol, nama fungsi internal, dan string referensi yang memudahkan reverse engineer merekonstruksi alur program via Ghidra, IDA Pro, atau Binary Ninja. Khususnya Golang, secara default menyematkan seluruh struktur package dan baris kode sumber di dalam tabel runtime `pclntab`.

`/vibe-obf-native` mengamankan binary mesin dengan **menghapus tabel simbol (*symbol stripping*), menerapkan obfuscasi compiler Go (`garble`), mengaktifkan Link-Time Optimization (LTO) inlining, dan memasang pengamanan memori Full RELRO/PIE**.

```
┌─────────────────────────────────────────────────────────────┐
│                    NATIVE ARMOR AXIOM                       │
│  "Strip symbols, inline routines via LTO, eliminate debug   │
│   metadata, and enforce hardware memory protections."       │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Vektor Pengerasan Binary Native

```mermaid
flowchart TD
    SRC["Source Code (Rust / C++ / Go)"] --> COMPILE["1. Hardened Compiler Flags (LTO, PIE, RELRO)"]
    COMPILE --> TOOL{"Bahasa Pemrograman?"}
    
    TOOL -- Golang --> GARBLE["2. Garble Obfuscator Build<br/>(garble -literals -tiny build)"]
    TOOL -- Rust / C++ --> LLVM["2. LLVM Passes / Strip Symbols<br/>(strip -s --strip-unneeded)"]
    
    GARBLE --> POST["3. Post-Link Binary Hardening"]
    LLVM --> POST
    POST --> SEC["4. Anti-Ptrace & Memory Tamper Guard"]
    SEC --> OUT["Hardened Native Executable / Shared Object (.so/.dylib)"]
```

---

## 3. Flag Kompilasi Pengerasan Baku (Rust, C/C++, Golang)

### 3.1 Rust (`Cargo.toml`)
```toml
[profile.release]
opt-level = 3
lto = true          # Link-Time Optimization melebur batas fungsi
codegen-units = 1   # Maksimalkan inlining dan kurangi petunjuk biner
panic = "abort"     # Buang metadata stack unwind
strip = true        # Otomatis buang seluruh simbol dan debug info
```

### 3.2 C / C++ (`clang` / `gcc`)
```bash
clang -O3 -fPIE -pie -Wl,-z,relro,-z,now \
      -fstack-protector-strong \
      -fvisibility=hidden \
      -s source.c -o hardened_binary
```

### 3.3 Golang (Pengerasan `pclntab` via `garble`)
```bash
# Menghapus nama package, mengacak nama fungsi, dan mengenkripsi literal string
garble -literals -tiny build -trimpath -ldflags="-s -w" -o hardened_app main.go
```

---

## 4. Mekanisme Anti-Debugging Native (`ptrace` Guard)

Penyisipan pemeriksaan integritas runtime saat inisialisasi binary:
```c
#include <sys/ptrace.h>
#include <unistd.h>
#include <stdlib.h>

void __attribute__((constructor)) anti_debug_init() {
    // Jika proses sudah di-attach oleh debugger (GDB / LLDB), ptrace akan gagal
    if (ptrace(PTRACE_TRACEME, 0, 1, 0) < 0) {
        _exit(1);
    }
}
```

---

## 5. Checklist Delivery /vibe-obf-native

```markdown
[ ] Seluruh tabel simbol (.symtab, .strtab) terverifikasi bersih (nm / objdump kosong).
[ ] Metadata Go pclntab dan runtime path tersamarkan (jika target Golang).
[ ] Proteksi memori modern (PIE, Stack Canary, Full RELRO) aktif pada binary ELF.
[ ] Binary tereksekusi mulus dengan argumen identik dan menghasilkan exit code yang sama.
```

---
*Enterprise Code Hardening Assurance — Yerly*
