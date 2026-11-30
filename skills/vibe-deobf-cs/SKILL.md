---
name: vibe-deobf-cs
description: >-
  Specialized C# / .NET Decompiler, IL Disassembler & De4dot Unpacker Mode.
  Use when Yerly asks to decompile .NET assemblies (DLL/EXE), clean obfuscated CIL,
  unpack ConfuserEx/Obfuscar, or analyze C# binaries with ILSpy or dnSpy.
---

# /vibe-deobf-cs — C# / .NET Decompiler & CIL Unpacker Mode

> **Mode:** .NET Assembly Unpacking, CIL Instruction Cleaning & C# Project Reconstruction  
> **Target Toolchains:** `de4dot`, `ilspycmd`, `dnSpy`, `ildasm`, `monodis`  
> **Enterprise Standard:** High-Fidelity .csproj Reconstruction & CIL Normalization  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-deobf-cs`

---

## 1. Visi & Filosofi Rekayasa Balik .NET

Banyak software korporat dan malware berbasis .NET diproteksi menggunakan obfuscator pihak ketiga (seperti ConfuserEx, .NET Reactor, atau Eazfuscator). Proteksi ini menambahkan proxy method fiktif, mengenkripsi string pool, dan mengacak nama simbol menjadi karakter yang tidak valid.

`/vibe-deobf-cs` mengembalikan assembly .NET menjadi project C# bersih dengan **membersihkan proteksi packer via `de4dot`, mendekripsi string pool in-memory, merapikan alur CIL, dan mendekompilasi seluruh assembly menjadi solusi `.csproj` yang dapat di-build ulang**.

```
┌─────────────────────────────────────────────────────────────┐
│                    .NET DEOBF AXIOM                         │
│  "Clean the CIL stream with de4dot, resolve string getters, │
│   and decompile to an idiomatic, recompilable C# project."  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Alur Deobfuskasi & Rekonstruksi Project C#

```mermaid
flowchart TD
    DLL["Assembly .NET Terproteksi (.dll / .exe)"] --> DETECT["1. Deteksi Packer (ConfuserEx, Reactor, Babel)"]
    DETECT --> D4D["2. Eksekusi de4dot Cleaner & Unpacker"]
    D4D --> CLEAN_DLL["Assembly .NET Bersih (.cleaned.dll)"]
    CLEAN_DLL --> ILSPY["3. Dekompilasi via ilspycmd (Project Mode)"]
    ILSPY --> PROJ["4. Rekonstruksi Struktur Solusi & Berkas .csproj"]
    PROJ --> REFAC["5. Refactoring Simbol Semantik & Penamaan Kelas"]
    REFAC --> OUT["Source Code C# Lengkap & Siap Kompilasi (.cs)"]
```

---

## 3. Eksekusi Pembersihan Assembly via `de4dot`

```bash
# 1. Pindai dan bersihkan obfuscator otomatis
de4dot target_assembly.dll -o target_assembly.cleaned.dll

# 2. Jika packer tidak terdeteksi secara otomatis, paksa tipe packer spesifik:
de4dot target_assembly.dll -p un -o target_assembly.cleaned.dll
```

Fungsi utama `de4dot`:
- Mendekripsi seluruh literal string yang diacak dalam metadata CIL.
- Menghapus proxy method yang hanya memanggil fungsi lain tanpa logika tambahan.
- Meratakan struktur kontrol percabangan CIL yang rusak.
- Menghapus atribut anti-decompiler (`[SuppressIldasm]`, anti-tamper hooks).

---

## 4. Rekonstruksi Menjadi Proyek C# Penuh (`ilspycmd`)

Setelah assembly bersih, dekompilasi seluruh struktur namespace menjadi project Visual Studio yang valid:

```bash
# Dekompilasi ke folder output dengan membuat berkas .csproj otomatis
ilspycmd -p -o ./ReconstructedProject target_assembly.cleaned.dll
```

---

## 5. Checklist Delivery /vibe-deobf-cs

```markdown
[ ] Packer .NET teridentifikasi dan berhasil dibongkar menggunakan de4dot.
[ ] String pool dan proxy method CIL berhasil dibersihkan.
[ ] Dekompilasi ilspycmd menghasilkan struktur direktori berkas .cs dan .csproj yang utuh.
[ ] Kode C# hasil rekonstruksi bebas dari karakter aneh dan siap dianalisis atau dikompilasi ulang.
```

---
*Enterprise Forensic Deobfuscation Assurance — Yerly*
