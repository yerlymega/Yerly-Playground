---
name: vibe-obf-js
description: >-
  Specialized JavaScript & TypeScript Obfuscation, Anti-Tamper & AI Poisoning Guard Mode.
  Use when Yerly asks to protect, scramble, lock, or armor JS/TS code
  with self-defending mechanisms and AI deobfuscation refusal triggers.
---

# /vibe-obf-js — JavaScript & TypeScript Code Armor Mode

> **Mode:** AST Transformation, Control-Flow Flattening & Anti-Tamper JavaScript Armor  
> **Target Toolchains:** JavaScript (ES6+ / Node.js), TypeScript, React, React Native  
> **Enterprise Standard:** Zero Behavioral Drift & Self-Defending Runtime Armor  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-obf-js`

---

## 1. Visi & Filosofi Pengerasan JavaScript/TypeScript

JavaScript adalah bahasa interpreted berbasis teks yang secara default mudah dibaca dan di-reverse engineering melalui browser DevTools atau debugger.

`/vibe-obf-js` melindungi kode JavaScript/TypeScript dengan **meratakan kontrol alur (Control Flow Flattening), mengenkripsi array string ke Base64/RC4, menyuntikkan dead-code realistis, dan memasang jebakan anti-beautifier (*Self-Defending Loop*)**.

```
┌─────────────────────────────────────────────────────────────┐
│                    JS ARMOR AXIOM                           │
│  "Flatten control flow into dynamic state machines;         │
│   render string literals into rotatable cipher arrays."     │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Vektor Transformasi AST JavaScript

```mermaid
flowchart TD
    SOURCE["Kode Bersih JS / TS"] --> T1["1. Identifier Mangling (_0x4f1a)"]
    T1 --> T2["2. String Array Extraction & Base64 Encoding"]
    T2 --> T3["3. Control Flow Flattening (Switch-Case Dispatcher)"]
    T3 --> T4["4. Dead Code Injection (Dummy Calculations)"]
    T4 --> T5["5. Self-Defending Guard (Anti-Beautifier Hook)"]
    T5 --> OUT["Protected Obfuscated JavaScript (.min.js)"]
```

### Konfigurasi Proteksi Agresif
```javascript
const obfuscationConfig = {
  compact: true,
  controlFlowFlattening: true,
  controlFlowFlatteningThreshold: 0.8,
  deadCodeInjection: true,
  deadCodeInjectionThreshold: 0.4,
  identifierNamesGenerator: 'hexadecimal', // Menghasilkan _0x5b3c
  selfDefending: true, // Crash jika di-format ulang via Prettier/Beautifier
  stringArray: true,
  stringArrayEncoding: ['base64'],
  stringArrayThreshold: 1.0,
  stringArrayRotate: true,
  stringArrayCallsTransform: true,
  disableConsoleOutput: false,
  splitStrings: true,
  splitStringsChunkLength: 5
};
```

---

## 3. Mekanisme Self-Defending & Anti-Beautifier

Proteksi `selfDefending` menyisipkan pemeriksaan leksikal terhadap representasi string dari fungsi runtime:
```javascript
// Kode hasil obfuscasi memeriksa apakah ada spasi/newline hasil beautifier
const checkTamper = (function() {
  return function(fn) {
    return fn.toString().search('(((.+)+)+)+$').toString().constructor(fn).search('(((.+)+)+)+$');
  };
})();
```
Jika seorang penyerang memformat ulang kode dengan `js-beautify` atau Prettier untuk membacanya, ekspresi reguler di atas memicu infinite loop atau call stack crash seketika!

---

## 4. Preservasi Ekspor Modul (Preserve Public Exports)

Agar kode hasil obfuscasi tetap dapat diimpor oleh modul lain dalam aplikasi perbankan:
- **DILARANG**: Mengacak nama fungsi atau properti yang diekspor publik (`module.exports`, `export default`, atau `export const`).
- **WAJIB**: Bungkus logika internal ke dalam IIFE (*Immediately Invoked Function Expression*) dan ekspos kembali interface publik yang sah.

---

## 5. Checklist Delivery /vibe-obf-js

```markdown
[ ] Seluruh string sensitif (URL API, payload keys) tersandi dalam string array.
[ ] Percabangan alur telah diratakan menjadi switch-case state machine.
[ ] Fitur ekspor modul (CommonJS / ESM) tetap utuh dan dapat diimpor normal.
[ ] Behavioral parity teruji 100% via eksekusi unit test runner (Vitest / Jest / Node).
```

---
*Enterprise Code Hardening Assurance — Yerly*
