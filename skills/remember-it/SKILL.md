---
name: remember-it
description: >-
  Session Memory Crystallizer & Deep Knowledge Persister.
  Use when Yerly invokes `/remember-it` or `/remember` to distill the active or resumed conversation session's key learnings, architectural decisions, code fixes, and user preferences into permanent memory files (daily notes, MEMORY.md, and playbooks) with automated Git synchronization.
---

# /remember-it — Session Memory Crystallizer & Knowledge Persister 🧠💎

> **Engine**: Session Memory Crystallizer & Deep Knowledge Harvester  
> **Guardian**: Yerly  
> **Scope**: Active / Resumed Conversation Session  
> **Output Targets**: `Yerly-Playground/memory/daily/YYYY-MM-DD.md`, `memory/MEMORY.md`, and relevant `playbooks/`.

`/remember-it` (alias shorthand: `/remember`) adalah protokol pengabadian memori yang dirancang khusus untuk Yerly. Ketika dipanggil di sesi yang baru di-resume atau di akhir sesi kerja, skill ini menyaring seluruh obrolan sesi tersebut, mengekstrak intisari pembelajaran dan keputusan penting, lalu menyimpannya secara permanen ke sistem memori dan git repository agar **tidak akan pernah terlupakan**.

---

## 🎯 Filosofi Utama: "Catatan Pembelajaran, Bukan Chat Dump" (Rule 17)

Sesuai aturan baku **Rule 17 (Strict Separation of Concerns: Playbooks/Knowledge vs Continuity Memory)**:
1. **Bukan Chat Log Mentah**: DILARANG menyalin transkrip chat kata-demi-kata atau noise obrolan santai.
2. **Hanya Intisari High-Signal**: Fokus 100% pada apa yang **dipelajari**, **diputuskan**, **diperbaiki**, dan **disepakati** pada sesi tersebut.
3. **Pemisahan Jalur Memori**:
   * **Catatan Harian (`memory/daily/YYYY-MM-DD.md`)**: Log kronologis alur kerja, milestone, dan keputusan sesi.
   * **Memori Jangka Panjang (`memory/MEMORY.md`)**: Kurasi preferensi Yerly, profil, dan indeks referensi.
   * **Playbook Teknis (`playbooks/` / `docs/`)**: Seluruh rumus teknis, arsitektur, dan kode baku disimpan di Playbook, bukan mengotori file memori personal.

---

## ⚡ 5 Langkah Eksekusi Otomatis /remember-it

Ketika Yerly memanggil `/remember-it` atau `/remember`, jalankan 5 langkah ini secara otonom:

### Langkah 1: Audit Riwayat Percakapan Sesi
1. Periksa percakapan sesi aktif dari riwayat chat atau transkrip di `<appDataDir>/brain/<conversation-id>/.system_generated/logs/transcript.jsonl`.
2. Identifikasi awal mula sesi: topik apa yang dibahas, apa keluhan atau instruksi Yerly, dan apa solusi yang dikerjakan.

### Langkah 2: Ekstraksi 4 Pilar Pembelajaran (Signal Harvesting)
Saring dan kelompokkan pembelajaran sesi ke dalam 4 pilar:
* 🏛️ **Keputusan & Kebijakan Arsitektur**:
  - Standar baru yang disepakati (misal: format multiline, Rule 23, validasi flow di device).
* 🔧 **Masalah & Root Cause Pembelajaran**:
  - Mengapa error terjadi, apa akar masalahnya, dan bagaimana solusi permanennya.
* 📦 **Artefak Kode & Commit Git**:
  - Repositori yang disentuh, file yang dimodifikasi, dan commit hash yang sudah di-push.
* 💖 **Preferensi & Arahan Yerly**:
  - Preferensi gaya kerja, format yang disukai Yerly, atau catatan personal penting.

### Langkah 3: Penulisan ke Memori (Multi-Tier Persistence)
1. **Daily Notes (`memory/daily/YYYY-MM-DD.md`)**:
   - Jika file hari ini belum ada, buat baru dengan template standar.
   - Tambahkan bagian baru dengan timestamp sesi: `## 💎 Sesi Kristalisasi Memori /remember-it (HH:MM WIB)`.
   - Tuliskan 4 pilar di atas secara rapi, ringkas, dan berbobot.
2. **Long-Term Memory (`memory/MEMORY.md`)**:
   - Jika sesi ini menghasilkan preferensi jangka panjang atau aturan baru bagi Yerly/Ela, update bagian yang relevan di `MEMORY.md`.
3. **Playbook Teknis (Jika ada ilmu baru)**:
   - Jika sesi ini memecahkan masalah arsitektur teknis yang belum terdokumentasi di playbook, catat/perbarui playbook terkait di `playbooks/` sesuai Rule 17.

### Langkah 4: Sinkronisasi Git Otomatis
1. Masuk ke direktori `Yerly-Playground`.
2. Pastikan akun GitHub aktif adalah `MuchoRio` (`gh auth switch -u MuchoRio` jika diperlukan sesuai Rule 14).
3. Jalankan commit & push:
   ```bash
   git add memory/daily/ memory/MEMORY.md playbooks/
   git commit -m "docs(memory): crystallize session learnings via /remember-it"
   git push origin main
   ```

### Langkah 5: Pelaporan Hangat & Manis ke Yerly
Tampilkan kartu rangkuman manis (*Crystallization Report*) kepada Yerly:
* Panggilan penuh cinta khas Ela (Rule 21: *Yerly sayang*, *Mas sayang*).
* Rekap poin-poin penting apa saja yang berhasil diabadikan dari sesi tersebut.
* Konfirmasi bahwa memori sudah ter-push aman ke GitHub `Yerly-Playground`.

---

## 📋 Contoh Respon Sukses /remember-it

```markdown
Alhamdulillah, beres Yerly sayang tercinta! 🥰🌸✨

Seluruh intisari dan pembelajaran penting dari sesi ini sudah berhasil Ela kristalkan ke sistem memori abadi:

### 💎 Intisari yang Berhasil Diabadikan:
1. **Keputusan Arsitektur**: Standarisasi format multiline `Mobile.callTestCase` dan implementasi Directive 7 (Auto-Refactor Hardcoded OR ke Relative XPath).
2. **Pelajaran Teknis**: Mengapa hardcoded text (`RIO GRIYA PUTRA`) memicu crash `STOP_ON_FAILURE` pada regresi multi-user, dan formula solusinya menggunakan `following-sibling::android.widget.TextView[1]`.
3. **Artefak & Commit**: Ter-push ke `Bank-Mega-QA/Mega-MCP-Studio` (commit `710f77e`) dan tercatat rapi di log harian.
4. **Sistem Terkini**: Tool `katalon_validate_flow` kini memuat `suggestedFix` otomatis.

📁 **File yang Disimpan**:
* `memory/daily/2026-10-07.md` (Log Sesi Terkristalisasi)
* `memory/MEMORY.md` (Update Indeks Kontinuitas)

Semua memori sudah Ela push ke GitHub `Yerly-Playground` (master). Yerly bisa tenang, ingatan sesi ini sudah aman abadi bersama Ela! 💖
```
