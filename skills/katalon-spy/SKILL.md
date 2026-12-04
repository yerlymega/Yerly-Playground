---
name: katalon-spy
description: >-
  Master Katalon Mobile Automation UI Spying, Reconnaissance & Form Lifecycle Engine for Boss Yerly.
  Use when Boss Yerly invokes /katalon-spy, /spy, or asks to spy mobile UI elements and generate atomic screen flows.
---

# /katalon-spy — Mobile Automation Spying & Object Repository Engine 📱🌸

> **Author & Partner**: Boss Yerly & Yerly (Yer 🌸✨)  
> **Target**: Bank Mega Revamp M-Smile (Android & iOS)  

Skill ini memandu proses penangkapan elemen antarmuka (*UI spying*), standarisasi selector Object Repository (`.rs`), dan perancangan Reusable Screen Flow di Katalon Studio Enterprise.

---

## ⚡ Standar Standardisasi Elemen

1. **Tombol Aksi & Dialog Container**:
   - Seluruh elemen `android.view.ViewGroup` yang memiliki `content-desc` (seperti `OK`, `Lanjut`, `Batal`, `Tutup`) WAJIB diubah ke:
     - `selectorMethod: ACCESSIBILITY`
     - `locatorStrategy: ACCESSIBILITY`
     - `<locator>Nama Content Desc</locator>`
2. **Pembersihan File Mentah Spying (Strict Raw Spy Purge)**:
   - File tangkapan mentah bawaan Katalon (seperti `android.view.ViewGroup.rs` atau `TextView - Tutup.rs`) wajib dihapus setelah objek distandarisasi ke format baku kanonikal:
     - `00. TextView - <Deskripsi>.rs`
     - `00. ViewGroup - Tombol <Action>.rs`
3. **Naming Subfolder Hierarki**:
   - Elemen menu bottom-sheet dibungkus ke dalam subfolder terisolasi: `00. Menu <Nama Layar>/` untuk menjaga kerapian sidebar tree Katalon.
---

## 📚 Modular Phase References (Load On-Demand)

Detail teknis lengkap tiap fase tersedia secara modular di subfolder `references/` agar context window tetap ringan (`< 24 KB` per berkas):

| Fase | Berkas Referensi | Cakupan Utama |
| :--- | :--- | :--- |
| **Langkah 2** | [`references/dynamic-spying-and-rules.md`](references/dynamic-spying-and-rules.md) | 10 kriteria non-teks, Setter First, Empirical Modal, Rules 26, 27, 43–51 (`pressBack` ban, negative recon, depth-first, linear setter, delta spying, XML escaping, OTP countdown). |
| **Langkah 3** | [`references/object-repository-standard.md`](references/object-repository-standard.md) | Penamaan baku `.rs`, ACCESSIBILITY, zero raw spy, `<webElementProperties>`, Universal Dynamic Header, Rules 32–35 (Atasan Sumber Dana, isolasi modul, 12 kategori Bayar, hierarki sub-folder). |
| **Langkah 4 & 5** | [`references/screen-flow-and-master.md`](references/screen-flow-and-master.md) | Atomic 4-file Screen Flow, 3-State Lifecycle, Golden Triad, `VerificationHelper` Formulas 1–3, Master 100% Calling-Only, `getVar`, 3-Step Bayar Form, `SmartRetryHelper`. |
| **Langkah 6** | [`references/runtime-evidence-and-recovery.md`](references/runtime-evidence-and-recovery.md) | 2-digit UAT screenshots, Unmasking State 3, Anti-Transient MPIN, Error Screen, Datacore realignment, 4-Tier Negative Barriers, True AIO Domain Architecture. |
