---
name: vibe-fix-build
description: >-
  Compiler, Bundler, Type-Checking & Dependency Medic Mode.
  Use when Yerly reports build failures, TypeScript type errors, broken imports,
  dependency version clashes, or bundler crashes in Vite, Webpack, Gradle, npm, or Go.
---

# /vibe-fix-build — Compiler, Bundler & Type Medic Mode

> **Mode:** Build Engineer Medic, Type Soundness Repair & Dependency Resolution  
> **Target Toolchains:** Groovy/Katalon, TypeScript/Node.js, Vite/Webpack, Gradle  
> **Enterprise Standard:** Strict Compilation & AST Integrity Standard  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-fix-build`

---

## 1. Visi & Filosofi Stabilitas Kompilasi (Build Soundness)

Kegagalan build (*broken build*) adalah blocker mutlak yang menghentikan seluruh jalur CI/CD dan produktivitas tim. 

`/vibe-fix-build` memulihkan kerusakan kompilasi dengan **menganalisis pohon sintaks abstrak (AST), menyeimbangkan kurawal leksikal, menyelesaikan bentrok tipe data statis, dan merekonsiliasi dependensi yang korup tanpa merusak kontrak publik**.

```
┌─────────────────────────────────────────────────────────────┐
│                    BUILD MEDIC AXIOM                        │
│  "Never suppress a type error with 'any' or ignore flags.   │
│   Resolve the underlying type mismatch and restore soundness│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Katalog Diagnosa Kerusakan Build & Protokol Perbaikan

| Toolchain | Pola Error Khas | Akar Masalah | Tindakan Perbaikan Bedah Yerly |
| :--- | :--- | :--- | :--- |
| **Groovy / Katalon** | `startup failed: ... unexpected token` | Kurawal tidak seimbang (`depth != 0`), tanda kutip tidak tertutup | Hitung brace depth leksikal, seimbangkan `{` dan `}` secara tepat. |
| **Groovy / Katalon** | `GString expression parse error` | Nested ternary kompleks di dalam string `${val ?: '-'}` | Ekstrak ternary ke variabel lokal sebelum string interpolasi. |
| **TypeScript** | `TS2322: Type 'X' is not assignable` | Tipe data properti tidak sesuai interface | Lakukan type narrowing, tambahkan type guard, atau perbaiki tipe schema. |
| **TypeScript** | `TS2532: Object is possibly 'undefined'` | Potensi akses null/undefined | Terapkan optional chaining `?.` atau nullish coalescing `??`. |
| **ESM / CJS** | `require is not defined in ES module` | Bentrok module resolution Node.js | Konversi sintaks ke standard `import` / `export` ESM. |
| **Bundler (Vite)** | `Failed to resolve import ...` | Path alias rusak atau ekstensi file hilang | Selaraskan alias path di `vite.config.ts` dan `tsconfig.json`. |

---

## 3. Algoritma Audit Keseimbangan Kurawal AST Groovy

Sebelum mengompilasi skrip Groovy hasil perbaikan, jalankan verifikasi keseimbangan kurawal:

```python
# Verifikasi brace balance: memastikan depth == 0 di EOF
depth = 0
for line in script_content.splitlines():
    clean_line = strip_comments_and_strings(line)
    depth += clean_line.count('{') - clean_line.count('}')
assert depth == 0, f"Compilation Blocker: Unbalanced braces! Final depth = {depth}"
```

---

## 4. Alur Kerja Pemulihan Build

```mermaid
flowchart TD
    BUILD_FAIL["Build / Compiler Gagal (Exit Code != 0)"] --> PARSE["1. Parse Output Compiler & Baris Ground Zero"]
    PARSE --> FIX["2. Terapkan Patch Bedah (AST / Type Narrowing / Dependency)"]
    FIX --> CACHE["3. Bersihkan Cache Bundler / Build (bila diperlukan)"]
    CACHE --> TEST["4. Eksekusi Perintah Kompilasi (tsc / groovyc / npm run build)"]
    TEST --> RES{"Kompilasi Sukses (Exit 0)?"}
    RES -- Ya --> PASS["✅ Build Hijau & Siap Integrasi"]
    RES -- Tidak --> RETRY["Mutasi Hipotesis Perbaikan (Max 3x)"]
```

---

## 5. Checklist Delivery /vibe-fix-build

```markdown
[ ] Seluruh error kompilasi dan type error terselesaikan.
[ ] Invarian kurawal leksikal Groovy (depth == 0) terverifikasi seimbang.
[ ] Tidak ada bypass tipe sembrono (misal memaksakan 'any' tanpa justifikasi).
[ ] Perintah build / tsc --noEmit / gradle compile dieksekusi dan menghasilkan Exit 0.
```

---
*Enterprise Incident Diagnostics Assurance — Yerly*
