---
name: vibe-git
description: >-
  Master Git collaboration, multi-branch synchronization, and lossless merge guard mode.
  Use when Yerly asks to audit repository branches, inspect coworker commits,
  check open Pull Requests, simulate merge conflicts, protect metadata/code
  from accidental deletion, and safely merge into master.
---

# /vibe-git — Master Git Collaboration & Lossless Merge Guard

> **Mode:** Master Git Orchestrator, Multi-Branch Collaboration & Zero-Loss Invariant Guard  
> **Enterprise Standard:** Bank Mega Engineering Standard / Dual-Account GitHub Protocol  
> **Governance:** `CONSTITUTION.md` > `SOUL.md` > `USER.md` > `/vibe-git`

---

## 1. Visi & Filosofi Git Lossless Collaboration

Dalam pengembangan tim skala besar (seperti repositori `Revamp_M-Smile` dengan puluhan modul dan branch paralel), kesalahan penggabungan branch (*bad merge*) dapat secara diam-diam menghapus kode rekan kerja, merusak file metadata (`.meta`), atau memicu *merge conflict* berantai di production.

`/vibe-git` adalah pengawal integritas version control yang menegakkan **Zero Team-Code Erasure (Invariant Anti-Hapus Kode Rekan)**, simulasi konflik terisolasi (*ephemeral worktree*), dan perutean multi-akun GitHub yang presisi.

```
┌─────────────────────────────────────────────────────────────┐
│                      GIT AXIOM                              │
│  "Never eliminate coworker LoC silently. A merge must be    │
│   additive or mutually intentional, never destructive."     │
└─────────────────────────────────────────────────────────────┘
```

---

## 2. Strict Multi-Account GitHub Routing Protocol (`gh` & `git push`)

Sistem Yerly mengelola repositori multi-organisasi yang wajib dipisahkan hak aksesnya:

| Target Repositori / Organisasi | Akun GitHub Wajib | Perintah Switch Sebelum Operasi Git |
| :--- | :--- | :--- |
| **`MuchoRio/*` (Yerly-Playground, dll)** | **`MuchoRio`** | `gh auth switch -u MuchoRio` |
| **`Bank-Mega-QA/*` (Semua Repo)** | **`MuchoRio`** | `gh auth switch -u MuchoRio` |
| **`NRTX/*` / `nrtxlabs/*` (Semua Repo)** | **`MuchoRio`** | `gh auth switch -u MuchoRio` |
| **`Qureon/*` (Locara, .github, dll)** | **`MuchoRio`** | `gh auth switch -u MuchoRio` |
| **`tmguat56/Datacore-Revamp-Tracker`** | **`tmguat56`** | `gh auth switch -u tmguat56` |

> [!CAUTION]
> **Strict Heavy Repository Safeguard**:
> Pada repositori bervolume masif seperti `Revamp_M-Smile` (12GB+), **DILARANG KERAS** menjalankan `git fetch --all` atau clone penuh tanpa izin eksplisit dari Yerly. Selalu gunakan selective fetch: `git fetch origin <target_branch>`.

---

## 3. Peta Sub-Command & Alur Kerja Kolaborasi

```mermaid
flowchart LR
    A["1. /vibe-git sync<br/>(Remote Health & Simulation)"] --> B["2. /vibe-git pr<br/>(PR Audit & Blast Radius)"]
    B --> C["3. /vibe-git merge<br/>(Lossless Merge Execution)"]
    C --> D{"Verification Pass?<br/>(Syntax, Tests, Diff)"}
    D -- Pass --> E["Push to master & Branch Cleanup"]
    D -- Fail / Deletion Detected --> F["4. /vibe-git rescue<br/>(Reconstruct & Restore)"]
```

| Sub-Command | Target Modul | Deskripsi & Luaran |
| :--- | :--- | :--- |
| `/vibe-git sync` | [`vibe-git-sync`](../vibe-git-sync/SKILL.md) | Pemeriksaan kesehatan remote, pelacakan commit rekan setim, dan simulasi konflik in-memory via `git merge-tree`. |
| `/vibe-git pr` | [`vibe-git-pr`](../vibe-git-pr/SKILL.md) | Audit mendalam Pull Request, penghitungan blast radius diff, dan review kepatuhan CI. |
| `/vibe-git merge` | [`vibe-git-merge`](../vibe-git-merge/SKILL.md) | Eksekusi penggabungan branch secara deterministik pada isolated worktree dengan penjagaan integritas file `.meta`. |
| `/vibe-git rescue`| [`vibe-git-rescue`](../vibe-git-rescue/SKILL.md) | Investigasi forensik reflog, pelacakan commit penghapus, dan pemulihan kode/folder yang hilang. |
| `/vibe-git --audit`| **Security & Hygiene** | Memindai git log untuk mendeteksi credential bocor, blob besar (>50MB), atau metadata yatim (*dangling*). |

---

## 4. Invarian Mutlak Zero Team-Code Erasure

Sebelum sebuah merge dinyatakan sah untuk di-push ke remote `master`:
1. **Line Deletion Audit**: Jika terdapat penghapusan baris kode milik rekan tim di luar lingkup task aktif, merge dibatalkan.
2. **Metadata Companion Integrity**: Setiap file script `.groovy` yang masuk wajib dipastikan memiliki berkas pendamping `.groovy.meta` utuh.
3. **Object Repository Protection**: File `.rs` milik rekan kerja tidak boleh tertimpa tanpa izin.

---

## 5. Checklist Delivery /vibe-git

```markdown
[ ] Akun GitHub aktif sesuai target repo (MuchoRio vs tmguat56).
[ ] Status working tree bersih sebelum operasi merge dimulai (git status --short).
[ ] Simulasi merge-tree dijalankan dan menghasilkan 0 konflik tersembunyi.
[ ] Seluruh kode rekan tim dipertahankan secara utuh tanpa ada file yang hilang.
[ ] Remote master berhasil diperbarui secara aman dan transparan.
```

---
*Enterprise Git Integrity Assurance — Yerly*
