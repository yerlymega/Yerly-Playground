---
name: vibe-obf-py
description: >-
  Specialized Python AST Obfuscation, String Encryption, Anti-Debugging & Bytecode Hardening Mode.
  Use when Yerly asks to protect, encrypt, armor, or package Python code against reverse engineering.
---

# /vibe-obf-py — Python Code Armor & Bytecode Hardening Mode

> **Mode:** Python AST Mangling, Dynamic Bytecode Marshalling & Anti-Ptrace Armor  
> **Target Runtimes:** CPython 3.10+, PyPy, Cython (.pyd/.so Native Extensions)  
> **Enterprise Standard:** Zero Behavioral Drift & Anti-Decompiler Bytecode Packaging  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-obf-py`

---

## 1. Visi & Filosofi Pengerasan Python

Python secara default menghasilkan bytecode (`.pyc`) yang sangat mudah didekompilasi kembali menjadi source code asli mendekati 1:1 menggunakan alat dekompiler modern seperti `uncompyle6` atau `pycdc`.

`/vibe-obf-py` menerapkan pertahanan berlapis: **pengacakan pohon AST (AST Mangling), enkripsi literal string in-memory, marshalling bytecode terkompresi, deteksi debugger (*anti-ptrace*), serta kompilasi C-extension via Cython**.

```
┌─────────────────────────────────────────────────────────────┐
│                    PYTHON ARMOR AXIOM                       │
│  "Bytecode alone is not protection. Combine AST mangling,   │
│   in-memory dynamic decryption, and anti-debugging traps."  │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Lapisan Pengerasan Kode Python (Defense Layers)

```mermaid
flowchart TD
    PY["Script Python Asli (.py)"] --> L1["Layer 1: AST Identifier Mangling<br/>(Ubah variabel ke _Il11_Il)"]
    L1 --> L2["Layer 2: In-Memory String Cipher<br/>(Enkripsi XOR / AES pada literal string)"]
    L2 --> L3["Layer 3: Anti-Debugging Hook<br/>(Deteksi sys.gettrace & gdb)"]
    L3 --> L4["Layer 4: Bytecode Compression & Marshalling<br/>(marshal.dumps + zlib + base64)"]
    L4 --> L5["Layer 5: Cython Native Compilation (Opsional)<br/>(Kompilasi ke binary C .so / .pyd)"]
    L5 --> OUT["Protected Python Executable / Module"]
```

---

## 3. Protokol Anti-Debugging & Anti-Tracer Runtime

Kode yang terproteksi memuat pemeriksaan lingkungan debugger secara berkala:

```python
import sys
import os

def _verify_execution_integrity():
    # 1. Deteksi sys.gettrace (aktif saat dipasang pdb/debugpy)
    if sys.gettrace() is not None:
        os._exit(1)
        
    # 2. Deteksi keberadaan framework hooking / LD_PRELOAD
    if "LD_PRELOAD" in os.environ or "DYLD_INSERT_LIBRARIES" in os.environ:
        os._exit(1)

_verify_execution_integrity()
```

---

## 4. Preservasi Titik Masuk & Public API

- **Magic Methods & Dunder Attributes**: Jangan pernah mengubah nama atribut bawaan Python (`__init__`, `__call__`, `__enter__`, `__exit__`, `__name__`).
- **Standard Library Interfaces**: Parameter fungsi yang dipanggil oleh framework eksternal (misal: FastAPI router, pytest fixtures) harus mempertahankan nama atau dibungkus dalam adapter aman.
- **Entrypoint Preservation**: Blok `if __name__ == '__main__':` harus tetap mengeksekusi alur utama secara mulus.

---

## 5. Checklist Delivery /vibe-obf-py

```markdown
[ ] Seluruh string literal sensitif terenkripsi in-memory dan tidak terbaca lewat strings / grep.
[ ] Identifier privat dan variabel lokal telah diacak tanpa merusak magic methods.
[ ] Hook anti-debug aktif dan menggugurkan proses jika mendeteksi tracing/gdb.
[ ] Behavioral parity terverifikasi 100% (script menghasilkan stdout/stderr dan exit code identik).
```

---
*Enterprise Code Hardening Assurance — Yerly*
