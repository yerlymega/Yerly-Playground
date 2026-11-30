---
name: vibe-deobf-js
description: >-
  Specialized JavaScript & TypeScript Deobfuscator, Unpacker, AST Cleaner & Beautifier Mode.
  Use when Yerly asks to deobfuscate, unminify, unpack, decode string arrays,
  or reverse-engineer obfuscated JavaScript/TypeScript code.
---

# /vibe-deobf-js — JavaScript & TypeScript AST Deobfuscator Mode

> **Mode:** AST Transformation, String Array Decoding & Control-Flow Deflattening  
> **Target Frameworks:** Obfuscator.io (javascript-obfuscator), Webpack Bundles, Terser/Uglify  
> **Enterprise Standard:** Safe AST Sandboxing & High-Fidelity Code Reconstruction  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-deobf-js`

---

## 1. Visi & Filosofi Deobfuskasi JavaScript Berbasis AST

Deobfuskasi yang hanya mengandalkan *find-and-replace* berbasis teks reguler (regex) pasti gagal menghadapi kode yang telah diacak dengan rotasi array dinamis dan perataan kontrol alur.

`/vibe-deobf-js` membedah kode JavaScript melalui **manipulasi Abstract Syntax Tree (AST): mengeksekusi emulator fungsi decoder string secara aman di sandbox terisolasi, menggantikan pemanggilan fungsi tersembunyi dengan string aslinya, merekonstruksi switch-case menjadi alur sekuensial linear, dan membersihkan dead code**.

```
┌─────────────────────────────────────────────────────────────┐
│                    JS DEOBF AXIOM                           │
│  "Never regex obfuscated code. Parse into AST, evaluate     │
│   the string decoder in a sandbox, and deflatten the state."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Alur Rekonstruksi AST JavaScript (AST Deobfuscation Pipeline)

```mermaid
flowchart TD
    OBF["Kode JavaScript Terobfuskasi (_0x...)"] --> AST["1. Parse ke AST (Babel Parser / Acorn)"]
    AST --> S1["2. Isolasi String Array & Rotation Loop"]
    S1 --> S2["3. Evaluasi Decoder Function di Node VM Sandbox"]
    S2 --> S3["4. Ganti Call Sites (_0x4f12(0x1)) dengan String Asli"]
    S3 --> S4["5. Constant Folding (0x10 + 0x4 -> 20) & Dead Code Removal"]
    S4 --> S5["6. Deflattening Control Flow (Bongkar Switch State Machine)"]
    S5 --> S6["7. Semantic Identifier Renaming & Code Formatting"]
    S6 --> CLEAN["Source Code Bersih, Linear, & Mudah Dibaca (.clean.js)"]
```

---

## 3. Protokol Penanganan Vektor Obfuskasi Khas

### 3.1 Pemecahan String Array (String Array Inlining)
```javascript
// SEBELUM: Memanggil getter array terotasi
var _0x5a12 = ['Hello\x20World', 'log'];
console[_0x4b12('0x1')](_0x4b12('0x0'));

// SESUDAH: Inlined langsung ke nilai aslinya
console.log("Hello World");
```

### 3.2 Pembongkaran Control Flow Flattening (Switch Deflattening)
Obfuscator sering mengubah alur sekuensial menjadi state machine acak:
```javascript
// SEBELUM: Loop switch berbasis urutan "2|0|1"
var _order = "2|0|1".split("|"), _idx = 0;
while (true) {
  switch (_order[_idx++]) {
    case "0": b = 2; continue;
    case "1": return a + b;
    case "2": a = 1; continue;
  } break;
}

// SESUDAH: Dinormalkan kembali menjadi alur sekuensial linear murni
a = 1;
b = 2;
return a + b;
```

---

## 4. Keamanan Eksekusi Emulator (Sandbox Isolation)

Saat mengevaluasi fungsi dekripsi string array yang disematkan dalam file:
- **Wajib di-sandbox**: Gunakan Node.js `vm.createContext({...})` tanpa akses ke `fs`, `net`, `child_process`, atau `process`.
- Mencegah payload *self-defending* atau *malware trigger* merusak lingkungan pengujian lokal saat dianalisis.

---

## 5. Checklist Delivery /vibe-deobf-js

```markdown
[ ] Seluruh pemanggilan fungsi decoder string array telah digantikan dengan string literal.
[ ] Operasi matematika konstan (constant folding) telah disederhanakan.
[ ] Alur percabangan switch-case telah diratakan kembali menjadi kode linear yang mudah dibaca.
[ ] Kode hasil rekonstruksi diformat rapi (beautified) dengan penamaan variabel semantik.
```

---
*Enterprise Forensic Deobfuscation Assurance — Yerly*
