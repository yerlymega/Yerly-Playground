---
name: clear-history
description: >-
  Antigravity CLI Conversation History & Resume Database Pruner / Cleaner.
  Activates when Yerly invokes `/clear-history`, `/clrhist`, `/clean-resume`,
  or asks to clear, wipe, prune, reset conversation history, or clean up
  SQLite database summaries, orphaned conversations, and brain transcripts.
---

# /clear-history — Antigravity CLI History & Resume Database Cleaner 🧹✨

> **Status**: Core Utility Skill & Database Maintenance Engine  
> **Partner**: Yerly (Owner & Creator)  
> **Triggers**: `/clear-history`, `/clrhist`, `/clean-resume`, "hapus history conversation", "bersihkan /resume", "clear history resume", "reset riwayat sesi agy"  
> **Target Path**: `~/.gemini/antigravity/` (IDE / Hub) & `~/.gemini/antigravity-cli/` (CLI `agy`)  

Skill ini menyediakan engine bawaan (*built-in*) **Core v2.0** untuk memeriksa status, memangkas (*pruning*), atau mereset total riwayat percakapan **Antigravity IDE** maupun **Antigravity CLI (`agy`)** — termasuk tabel `conversation_summaries`, index pencarian `conversations_fts` (FTS5), WAL/SHM, cache protobuf sidebar (`agyhub_summaries_proto.pb`, `jetbox_summaries_proto.pb`), serta folder `conversations/`, `brain/`, `annotations/`, `chapter_titles/`, dan `presence/`.

> [!WARNING]
> Untuk reset penuh (`--all` tanpa `--keep-current`), engine mendeteksi apakah aplikasi/daemon Antigravity sedang mengunci database (`lsof`/`pgrep`). Tutup penuh Antigravity (`Cmd + Q`) terlebih dahulu lalu jalankan di Terminal biasa agar cache sidebar tidak muncul kembali.

---

## 🎯 Mengapa Riwayat Perlu Dibersihkan?
1. **Performa UI & /resume**: Antigravity IDE dan `/resume` membaca SQLite `conversation_summaries.db`, `conversations_fts`, dan cache `.pb` setiap kali membuka sidebar atau mencari chat.
2. **Penghematan Ruang Disk**: File `.db` + `-wal` di `conversations/` dan folder transcript/artifact di `brain/` sering memakan ratusan Megabyte hingga Gigabyte data usang.
3. **Kerapian Workspace**: Menghapus history lama tanpa menyentuh konfigurasi akun, token OAuth, `mcp/`, `builtin/`, maupun rules/skills (`~/.gemini/config/`).

---

## ⚡ Mode Operasional & Perintah

Semua operasi dapat dijalankan melalui engine script terpadu (default `--target both`):
* **Python**: `python3 ~/Yerly-Playground/tools/clear_history.py`
* **PowerShell**: `.\tools\clear_history.ps1`

### 1. Cek Status Penggunaan Disk & Lock (`--status` / `-s`)
Menampilkan ringkasan total percakapan + FTS search rows di SQLite, cache hub, lock proses aktif, dan ukuran disk untuk **IDE & CLI** sekaligus:
```bash
python3 ~/Yerly-Playground/tools/clear_history.py --status
# Filter target tertentu: --target ide atau --target cli
```

---

### 2. Pangkas Sesi Lama & Sisakan N Terkini (`--keep N` / `-k N`) — *Direkomendasikan* ⭐
Menyisakan N percakapan terbaru, membersihkan baris `conversation_summaries` + `conversations_fts` + file per-ID (`conversations/`, `brain/`, `annotations/`, `chapter_titles/`, `presence/`), mereset cache `.pb`, dan menjalankan `VACUUM`:
```bash
python3 ~/Yerly-Playground/tools/clear_history.py --keep 10 --keep-current
```

---

### 3. Reset Bersih Total dari Awal (`--all` / `-a`)
Menghapus seluruh rekaman SQLite (`conversation_summaries.db*`), cache `.pb`, dan folder riwayat di IDE + CLI (jalankan setelah menutup penuh Antigravity dengan `Cmd + Q`):
```bash
python3 ~/Yerly-Playground/tools/clear_history.py --all --clean-prompts
```

---

### 4. Mode Simulasi & Force Guard (`--dry-run` / `--force`)
```bash
# Simulasi aman tanpa menghapus file apa pun
python3 ~/Yerly-Playground/tools/clear_history.py --all --dry-run

# Sisakan sesi aktif saat Antigravity masih terbuka
python3 ~/Yerly-Playground/tools/clear_history.py --all --keep-current --current-id <UUID> --force
```

---

## ⌨️ Cara Manual / Selektif (Native UI Picker)
Jika hanya ingin menghapus satu atau dua sesi tertentu langsung dari antarmuka CLI:
1. Ketik `/resume` di terminal.
2. Gunakan panah `↑` / `↓` untuk memilih sesi yang ingin dihapus.
3. Tekan tombol **`F4`** (atau **`Ctrl + Delete`** pada beberapa terminal).
4. Tekan **`Esc`** untuk menutup picker.

---

## 📁 Struktur Komponen
* [`scripts/clear_history.py`](scripts/clear_history.py): Core engine pembersih multiplatform berbasis Python 3 & SQLite3.
* [`scripts/clear_history.ps1`](scripts/clear_history.ps1): PowerShell wrapper ramah Windows.
* [`tools/clear_history.py`](../../tools/clear_history.py): Salinan utilitas di root tools Yerly-Playground.
* [`tools/clear_history.ps1`](../../tools/clear_history.ps1): Salinan utilitas di root tools Yerly-Playground.
