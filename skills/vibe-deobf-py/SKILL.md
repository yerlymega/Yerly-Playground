---
name: vibe-deobf-py
description: >-
  Specialized Python Bytecode Decompiler, PyInstaller Extractor & Opcode Forensics Mode.
  Use when Yerly asks to decompile .pyc files, unpack PyInstaller executables,
  analyze Python bytecode, or reconstruct obfuscated Python scripts.
---

# /vibe-deobf-py — Python Bytecode Decompiler & Unpacker Mode

> **Mode:** Python Bytecode Disassembly, PyInstaller Extraction & Dynamic Marshal Hooking  
> **Target Toolchains:** `pycdc` (Decompyle++), `pyinstxtractor`, Python `dis` engine, `uncompyle6`  
> **Enterprise Standard:** Forensic Bytecode Reconstruction & Magic Header Restoration  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-deobf-py`

---

## 1. Visi & Filosofi Rekayasa Balik Python

Executable Python yang dikemas via PyInstaller atau script yang didistribusikan dalam format `.pyc` sering kali disangka "aman" oleh pengembangnya. Secara teknis, struktur bytecode CPython mempertahankan pohon instruksi virtual machine lengkap.

`/vibe-deobf-py` membongkar proteksi Python dengan **mengekstrak arsip PyInstaller, memulihkan magic header 16-byte pada berkas `.pyc`, mendekompilasi bytecode menjadi source code CPython bersih via `pycdc`, dan melakukan hooking in-memory pada fungsi `marshal.loads`/`exec`**.

```
┌─────────────────────────────────────────────────────────────┐
│                    PYTHON DEOBF AXIOM                       │
│  "Bytecode is merely serialized VM instructions. Reconstruct│
│   the magic bytes, decompile the AST, and intercept exec()."│
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Alur Dekonstruksi PyInstaller & Bytecode Python

```mermaid
flowchart TD
    EXE["PyInstaller Executable (.exe / ELF)"] --> EXT["1. Ekstraksi Arsip via pyinstxtractor.py"]
    EXT --> PYC["2. Berkas .pyc Tanpa Magic Header (struct / entrypoint)"]
    PYC --> FIX["3. Inject Magic Bytes 16-Byte Sesuai Versi Python"]
    FIX --> DEC["4. Dekompilasi Bytecode via pycdc (Decompyle++)"]
    DEC --> AST["5. Analisis AST & Hooking Marshal Dinamis"]
    AST --> OUT["Source Code Python Asli (.clean.py)"]
```

---

## 3. Protokol Pemulihan Magic Header `.pyc` (Magic Bytes Injection)

PyInstaller menghapus 16 byte pertama (magic header & timestamp) dari file entrypoint utama untuk mencegah dekompilasi langsung. Yerly memulihkannya dengan menyalin magic header dari `struct.pyc`:

```python
# Menyalin 16 byte header dari struct.pyc ke entrypoint utama
with open("extracted/struct.pyc", "rb") as f_struct:
    magic_header = f_struct.read(16)

with open("extracted/main_payload", "rb") as f_target:
    payload_data = f_target.read()

with open("extracted/main_restored.pyc", "wb") as f_out:
    f_out.write(magic_header + payload_data)
```

Setelah magic header terpasang, file dapat didekompilasi seketika menggunakan:
```bash
pycdc extracted/main_restored.pyc > reconstructed_source.py
```

---

## 4. Hooking Dinamis untuk Skrip Terenkripsi (In-Memory Interception)

Untuk skrip yang menggunakan enkripsi bertingkat dengan wrapper `exec(eval(marshal.loads(...)))`:

```python
# Interceptor script yang menangkap kode tepat sebelum dieksekusi
import marshal
import builtins

_orig_exec = builtins.exec
def _hooked_exec(code_obj, *args, **kwargs):
    if hasattr(code_obj, 'co_code'):
        print("[*] Captured Decrypted Code Object:", code_obj.co_name)
        import dis
        dis.dis(code_obj)
    elif isinstance(code_obj, str):
        print("[*] Captured Raw Source Code:\n", code_obj)
    # Jangan eksekusi payload berbahaya
    return None

builtins.exec = _hooked_exec
```

---

## 5. Checklist Delivery /vibe-deobf-py

```markdown
[ ] Seluruh payload arsip PyInstaller berhasil diekstrak ke direktori sandbox.
[ ] Magic header 16-byte berhasil dipulihkan pada berkas .pyc target.
[ ] Dekompilasi pycdc menghasilkan kode Python yang lengkap dan sintaksis valid.
[ ] Skrip hasil rekonstruksi diformat rapi sesuai standar PEP 8 (black / ruff).
```

---
*Enterprise Forensic Deobfuscation Assurance — Yerly*
