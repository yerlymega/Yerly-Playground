---
name: vibe-git-sync
description: >-
  Repository remote sync, multi-branch health check, and conflict simulation mode.
  Use when Yerly asks to sync repository remotes, check all coworker branches
  for new commits, audit pull requests, and simulate merge conflicts before merging.
---

# /vibe-git-sync — Multi-Branch Health Check & Conflict Simulation Mode

> **Mode:** Git Remote Synchronizer, Branch Health Auditing & In-Memory Conflict Simulation  
> **Enterprise Standard:** Bank Mega Version Control Protocol / Git 2.38+ Tree Engine  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-git-sync`

---

## 1. Visi & Filosofi Sinkronisasi Preventif

Melakukan `git merge` atau `git pull` secara langsung tanpa simulasi awal seperti mengemudi dengan mata tertutup di persimpangan padat. 

`/vibe-git-sync` melakukan audit kesehatan branch dan **simulasi penggabungan in-memory tanpa menyentuh disk working tree fisik**, mendeteksi konflik dan divergensi sebelum ada satupun baris kode yang termodifikasi di direktori kerja.

```
┌─────────────────────────────────────────────────────────────┐
│                     SYNC AXIOM                              │
│  "Simulate in memory before applying on disk. Zero surprises│
│   in working tree state."                                   │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Pemeriksaan Kesehatan Multi-Branch (Multi-Branch Health Check)

Sebelum sinkronisasi, skrip memetakan status divergensi cabang lokal terhadap remote:

```bash
# Audit komparasi branch lokal vs remote (Ahead / Behind)
git for-each-ref --format="%(refname:short) %(upstream:track)" refs/heads/
```

### Tabel Status Kesehatan Cabang

| Kondisi Cabang | Indikator Git | Risiko | Tindakan AI Yerly |
| :--- | :--- | :---: | :--- |
| **Up to Date** | `[identical]` | Nol | Aman. Lanjutkan ke langkah berikutnya. |
| **Behind Remote** | `[behind N]` | Rendah | Cabang remote memiliki update baru; lakukan fast-forward aman. |
| **Ahead of Remote** | `[ahead N]` | Rendah | Ada commit lokal belum ter-push; verifikasi sebelum push. |
| **Diverged** | `[ahead M, behind N]` | **Tinggi** | Ada cabang bercabang; wajib disimulasikan konflik sebelum merge! |

---

## 3. Simulasi Konflik In-Memory (`git merge-tree`)

Dengan memanfaatkan kapabilitas Git 2.38+, Yerly menjalankan simulasi penggabungan murni di RAM tanpa mengubah working tree:

```bash
# Menemukan base commit bersama
BASE_COMMIT=$(git merge-base HEAD origin/<feature_branch>)

# Menjalankan simulasi merge-tree 3-way in-memory
git merge-tree "$BASE_COMMIT" HEAD origin/<feature_branch>
```

```mermaid
flowchart TD
    SIM["Jalankan git merge-tree in-memory"] --> CHK{"Ada Konflik Terdeteksi?"}
    CHK -- "Exit 0 & Bersih" --> GREEN["✅ CLEAN MERGE READY<br/>Tampilkan daftar file termodifikasi<br/>Rekomendasikan eksekusi /vibe-git-merge"]
    CHK -- "Conflict Markers Muncul" --> RED["⚠️ CONFLICT DETECTED<br/>Identifikasi file & baris yang bentrok<br/>Klasifikasikan tipe konflik (Content vs Rename/Delete)"]
```

### Klasifikasi Tipe Konflik:
1. **Content Conflict**: Dua branch mengubah baris yang berdekatan pada method yang sama $\rightarrow$ Memerlukan resolusi semantik (pertahankan fungsionalitas kedua pihak).
2. **Metadata Conflict**: Konflik pada file `.meta` atau XML `.rs` $\rightarrow$ Resolusi terstruktur (jangan biarkan tag XML rusak).
3. **Modify/Delete Conflict**: Satu branch memodifikasi file sementara branch lain menghapusnya $\rightarrow$ Wajib eskalasi ke Yerly sebelum file terhapus permanen!

---

## 4. Heavy Repository Safe-Fetch Protocol

Untuk repositori bervolume masif (seperti `Revamp_M-Smile` 12GB+):
- **DILARANG**: `git fetch --all --prune` (dapat memicu timeout jaringan dan membekukan sistem).
- **WAJIB**: Lakukan selective fetch hanya pada remote branch yang dituju:
  ```bash
  git fetch origin <target_branch> --depth=50
  ```

---

## 5. Checklist Delivery /vibe-git-sync

```markdown
[ ] Akun GitHub aktif diverifikasi sebelum melakukan operasi network (gh auth status).
[ ] Fetch dijalankan secara selektif tanpa membebani disk untuk repositori besar.
[ ] Laporan Ahead/Behind dipaparkan dengan jelas untuk setiap branch aktif.
[ ] Simulasi merge-tree berhasil dijalankan tanpa meninggalkan sisa file sementara.
[ ] Rekomendasi langkah selanjutnya (apakah aman di-merge atau butuh resolusi) disampaikan ke Yerly.
```

---
*Enterprise Git Integrity Assurance — Yerly*
