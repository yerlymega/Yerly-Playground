---
name: vibe-git-rescue
description: >-
  Coworker code rescue, accidental file deletion recovery, and Git history reconstruction mode.
  Use when files/folders have disappeared after a merge, when a teammate's branch
  accidentally deleted files, or when specific historical commits need to be safely restored.
---

# /vibe-git-rescue — Code Rescue, Deletion Recovery & Git Forensics Mode

> **Mode:** Git Forensics, Accidental Deletion Recovery & History Reconstruction  
> **Enterprise Standard:** Bank Mega Version Control Rescue Protocol / Git Reflog Engine  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-git-rescue`

---

## 1. Visi & Filosofi Penyelamatan Kode (Code Rescue Forensics)

Dalam kolaborasi Git dinamis, insiden seperti salah resolve konflik, `git reset --hard` yang tidak sengaja, atau merge destruktif dapat melenyapkan file dan folder penting tanpa disadari oleh tim selama berhari-hari.

`/vibe-git-rescue` adalah unit gawat darurat Git Yerly yang melakukan **pelacakan forensik pada Git Reflog, rekonstruksi commit yang hilang (*dangling objects*), dan pemulihan bedah terhadap file/folder yang terhapus secara utuh**.

```
┌─────────────────────────────────────────────────────────────┐
│                    RESCUE AXIOM                             │
│  "Nothing in Git is truly lost until garbage-collected.     │
│   Reflog and tree objects hold the forensic truth."         │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Alur Investigasi Forensik (Forensic Incident Protocol)

Ketika Yerly melaporkan *"file X hilang"* atau *"folder Y kok lenyap setelah merge"*:

```mermaid
flowchart TD
    REP["Laporan Insiden: File / Folder Hilang"] --> F1["1. Scan Git Deletion Filter<br/>git log --diff-filter=D --summary"]
    F1 --> F2["2. Identifikasi Commit Penghapus<br/>Temukan Commit Hash & Author"]
    F2 --> F3["3. Cari Versi Terakhir yang Valid<br/>git rev-list -n 1 HEAD -- path"]
    F3 --> F4["4. Eksekusi Pemulihan Bedah<br/>git checkout &lt;commit&gt;~1 -- path"]
    F4 --> F5["5. Validasi Integritas File & .meta<br/>Cek kelengkapan script & metadata"]
    F5 --> OUT["✅ Berkas Pulih & Laporan rescue-report.md Siap"]
```

---

## 3. Perintah-Perintah Forensik & Pemulihan Bedah

### 3.1 Melacak Kapan File Terhapus dan Oleh Siapa
```bash
# Mencari commit yang menghapus file tertentu
git log --diff-filter=D --summary -- "Test Cases/Transfer/TC_Transfer_BIFAST.tc"

# Melihat detail commit penghapus
git show --stat <commit_hash>
```

### 3.2 Memulihkan Berkas Tunggal Tanpa Mengubah Branch Aktif
```bash
# Memulihkan file tepat sebelum commit penghapus terjadi
git checkout <commit_hash>~1 -- "Test Cases/Transfer/TC_Transfer_BIFAST.tc"
git checkout <commit_hash>~1 -- "Scripts/Transfer/TC_Transfer_BIFAST/"
```

### 3.3 Memulihkan Seluruh Direktori / Modul yang Lenyap
```bash
# Memulihkan seluruh folder modul dari commit sehat terakhir
git restore --source=<commit_hash>~1 -- "Object Repository/Transfer/"
```

### 3.4 Menyelamatkan Commit yang Terlepas (*Dangling Commits / Reset --hard*)
Jika terjadi `git reset --hard` yang menghapus commit lokal yang belum di-push:
```bash
# Buka riwayat pergerakan HEAD
git reflog show HEAD@{now} -n 25

# Buat branch penyelamat di commit yang hilang
git branch rescue-salvaged-work HEAD@{1}
```

---

## 4. Invarian Khusus Pemulihan Katalon Studio & Bank Mega

Saat memulihkan script automasi Katalon:
1. **Aturan Pasangan Atomik**: Jika memulihkan file `.groovy` di folder `Scripts/`, **WAJIB** sekaligus memulihkan file pendamping `.groovy.meta` dan file deskriptor di `Test Cases/`.
2. **Object Repository Integrity**: Pastikan berkas `.rs` yang dipulihkan memiliki struktur XML yang valid dan tidak terpotong.
3. **Penyusunan Laporan Penyelamatan (`rescue-report.md`)**:
   Dokumentasikan rincian pemulihan:
   - Nama-nama file/folder yang diselamatkan.
   - Hash commit penyebab penghapusan.
   - Hash commit sumber restorasi.
   - Verifikasi SHA-256 berkas yang dipulihkan.

---

## 5. Checklist Delivery /vibe-git-rescue

```markdown
[ ] Commit penghapus dan commit sumber pemulihan teridentifikasi secara presisi.
[ ] File dan folder yang hilang berhasil dipulihkan ke working directory.
[ ] Berkas pendamping (.meta) ikut terpulihkan secara lengkap.
[ ] Kode yang dipulihkan lolos validasi sintaks dan kurawal AST Groovy (depth == 0).
[ ] Ringkasan forensik disampaikan ke Yerly secara transparan dan terperinci.
```

---
*Enterprise Git Integrity Assurance — Yerly*
