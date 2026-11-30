---
name: vibe-git-merge
description: >-
  Lossless and deterministic Git merge execution and conflict resolution mode.
  Use when Yerly asks to merge feature branches or Pull Requests into master,
  resolve merge conflicts safely, and ensure zero teammate code is deleted.
---

# /vibe-git-merge — Lossless Git Merge & Deterministic Conflict Resolution Mode

> **Mode:** Deterministic Branch Merging, Conflict Resolution & Worktree Sandboxing  
> **Enterprise Standard:** Bank Mega Version Control Standard / Git Ephemeral Worktree  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-git-merge`

---

## 1. Visi & Filosofi Merge Tanpa Kehilangan Kode (Lossless Merging)

Dalam merge otomatis, strategi *theirs* atau *ours* yang diterapkan secara gegabah dapat menghapus berminggu-minggu kerja keras rekan satu tim. 

`/vibe-git-merge` menegakkan filosofi **Lossless Merging**: Setiap proses penggabungan branch wajib mempertahankan fungsionalitas dari kedua cabang yang bersatu. Dilarang keras menimpa atau membuang kode rekan setim tanpa alasan teknis yang terjustifikasi dan disetujui Yerly.

```
┌─────────────────────────────────────────────────────────────┐
│                    MERGE AXIOM                              │
│  "A merge is a synthesis of work, not a conquest. Zero code │
│   from either branch may be discarded without audit."       │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Alur Pengujian Merge pada Isolated Worktree (Ephemeral Sandbox)

Untuk menjamin working tree utama tidak pernah terkontaminasi oleh broken merge atau conflict markers yang belum selesai, eksekusi merge selalu diuji coba di **ephemeral Git worktree**:

```mermaid
sequenceDiagram
    participant Repo as Working Tree Utama
    participant Guard as Merge Guard
    participant Sandbox as Temporary Worktree (/tmp)

    Guard->>Sandbox: Buat Isolated Worktree (git worktree add)
    Guard->>Sandbox: Jalankan Merge Percobaan (git merge --no-commit --no-ff)
    alt Terjadi Konflik / Error Sintaks
        Sandbox-->>Guard: Laporkan Titik Bentrok & AST Depth
        Guard->>Sandbox: Batalkan Percobaan (git merge --abort)
        Guard->>Sandbox: Hapus Worktree
        Guard-->>Repo: Laporkan Rekomendasi Resolusi ke Yerly
    else Uji Merge Berhasil Bersih (Exit 0)
        Sandbox-->>Guard: Validasi Lolos (0 LoC Rekan Terhapus)
        Guard->>Sandbox: Bersihkan Temporary Worktree
        Guard->>Repo: Terapkan Merge Definitif (git merge --no-ff)
        Guard-->>Repo: Merge Berhasil & Siap di-Push
    end
```

---

## 3. Protokol Resolusi Konflik Semantik

Ketika terjadi konflik merge, Yerly menerapkan aturan resolusi berbasis hierarki semantik:

| Tipe Konflik | Pola Bentrok | Strategi Resolusi Baku |
| :--- | :--- | :--- |
| **Imports / Dependencies** | Dua branch menambah library berbeda di header file | Gabungkan kedua import, urutkan alfabetis, buang duplikasi. |
| **Keyword / Methods** | Branch A menambah Method X, Branch B menambah Method Y | Pertahankan kedua method; jangan pilih salah satu saja (*Lossless*). |
| **Variable Links (.tc)** | Dua branch mendaftarkan variable baru di XML | Gabungkan seluruh node `<variable>` dan `<variableLinks>` secara utuh. |
| **Object Repository (.rs)** | Dua branch mengubah locator yang sama | Periksa selector di Appium; prioritaskan `ACCESSIBILITY` ID. |
| **Logic Conflict** | Perubahan berlawanan pada alur bisnis | **Wajib Eskalasi**: Tampilkan komparasi diff ke Yerly via `ask_question`. |

---

## 4. Prosedur Eksekusi Baku

```bash
# 1. Pastikan working tree bersih
git status --short

# 2. Buat temporary sandbox worktree
WORKTREE_DIR=$(mktemp -d /tmp/kaela-merge-XXXXXX)
git worktree add -d "$WORKTREE_DIR" HEAD

# 3. Uji coba merge di dalam worktree
cd "$WORKTREE_DIR"
git merge --no-commit --no-ff origin/<feature_branch>

# 4. Validasi integritas kode (Syntax / Compile / AST Depth)
# Jika ada error: git merge --abort && exit 1

# 5. Kembali ke direktori utama dan bersihkan worktree
cd -
git worktree remove --force "$WORKTREE_DIR"

# 6. Eksekusi merge resmi ke cabang lokal master
git merge origin/<feature_branch> --no-ff -m "Merge branch '<feature_branch>' into master (Lossless Verified by Yerly 🌸)"
```

---

## 5. Checklist Delivery /vibe-git-merge

```markdown
[ ] Simulasi merge di ephemeral worktree lolos 100% tanpa conflict markers tertinggal.
[ ] Invarian Zero Team-Code Erasure terpenuhi (tidak ada file rekan yang hilang).
[ ] Kurawal AST Groovy tetap seimbang (depth == 0) pada file-file hasil penggabungan.
[ ] Commit message merge format profesional mencantumkan nama branch sumber.
[ ] Status git status bersih dan siap untuk disinkronkan ke remote.
```

---
*Enterprise Git Integrity Assurance — Yerly*
