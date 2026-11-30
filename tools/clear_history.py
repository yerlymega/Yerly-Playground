#!/usr/bin/env python3
"""
Antigravity IDE & CLI Conversation History Cleaner (Core v2.0)
Author: muchoRio & Kaela Kovalskia (Ela 🌸)

Covers both storage roots:
  - IDE / Antigravity Hub : ~/.gemini/antigravity
  - CLI (`agy`)           : ~/.gemini/antigravity-cli

Safely cleans SQLite (`conversation_summaries` + `conversations_fts` FTS5 index),
WAL sidecars (`-wal`, `-shm`), protobuf hub caches (`agyhub_summaries_proto.pb`,
`jetbox_summaries_proto.pb`), and per-conversation directories (`conversations/`,
`brain/`, `annotations/`, `chapter_titles/`, `presence/`), while preserving settings,
OAuth tokens, skills, builtin docs, and MCP configurations.
"""

import argparse
import os
import platform
import shutil
import sqlite3
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Set, Tuple

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

DEFAULT_IDE_DIR = Path.home() / ".gemini" / "antigravity"
DEFAULT_CLI_DIR = Path.home() / ".gemini" / "antigravity-cli"

DB_NAME = "conversation_summaries.db"
DB_SIDECARS = (f"{DB_NAME}-wal", f"{DB_NAME}-shm")
SUMMARY_CACHE_FILES = ("agyhub_summaries_proto.pb", "jetbox_summaries_proto.pb")
PER_ID_SUBDIRS = ("conversations", "annotations", "chapter_titles", "presence")
BRAIN_SUBDIR = "brain"
HISTORY_FILE = "history.jsonl"


def format_size(bytes_size: int) -> str:
    """Human-readable byte formatting."""
    size = float(bytes_size)
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    return f"{size:.2f} TB"


def get_path_size(target: Path) -> int:
    """Calculates total size in bytes for a file or directory tree."""
    if not target.exists():
        return 0
    if target.is_file():
        try:
            return target.stat().st_size
        except OSError:
            return 0
    total = 0
    for root, _, files in os.walk(target):
        for fname in files:
            try:
                total += (Path(root) / fname).stat().st_size
            except OSError:
                pass
    return total


def extract_conversation_stem(entry_name: str) -> str:
    """Extracts the conversation UUID stem before the first dot (handles .db, .db-wal, .pbtxt, .lock)."""
    return entry_name.split(".", 1)[0]


def resolve_target_dirs(target: str = "both", explicit_dir: str = "") -> List[Tuple[str, Path]]:
    """Resolves active Antigravity storage directories according to CLI target options."""
    env_dir = os.environ.get("ANTIGRAVITY_CLI_DIR", "").strip()
    if explicit_dir:
        return [("Custom", Path(explicit_dir).expanduser())]
    if env_dir:
        return [("Custom", Path(env_dir).expanduser())]

    candidates: List[Tuple[str, Path]] = []
    normalized = target.lower()
    if normalized in ("both", "auto", "ide") and DEFAULT_IDE_DIR.exists():
        candidates.append(("IDE / Antigravity Hub", DEFAULT_IDE_DIR))
    if normalized in ("both", "auto", "cli") and DEFAULT_CLI_DIR.exists():
        candidates.append(("CLI (agy)", DEFAULT_CLI_DIR))
    return candidates


def is_db_locked_by_process(base_dir: Path) -> bool:
    """Best-effort check whether an active process holds the summaries DB or Antigravity IDE is open."""
    db_path = base_dir / DB_NAME
    sys_name = platform.system()
    if sys_name in ("Darwin", "Linux"):
        if db_path.exists() and shutil.which("lsof"):
            res = subprocess.run(["lsof", "-t", str(db_path)], capture_output=True, text=True)
            if res.returncode == 0 and res.stdout.strip():
                return True
        # Also verify main GUI binary on macOS for IDE directory to protect protobuf hub cache
        if base_dir.resolve() == DEFAULT_IDE_DIR.resolve() and shutil.which("pgrep"):
            gui_proc = subprocess.run(["pgrep", "-f", "Antigravity IDE.app/Contents/MacOS"], capture_output=True, text=True)
            if gui_proc.returncode == 0 and gui_proc.stdout.strip():
                return True
    elif sys_name == "Windows":
        res = subprocess.run(["tasklist", "/FI", "IMAGENAME eq Antigravity.exe"], capture_output=True, text=True)
        if "Antigravity.exe" in res.stdout:
            return True
    return False


def query_db_stats(db_path: Path) -> Dict[str, object]:
    """Reads summary counts, FTS row counts, and newest sessions without mutating DB."""
    stats: Dict[str, object] = {
        "exists": db_path.exists(),
        "size": get_path_size(db_path) + sum(get_path_size(db_path.parent / s) for s in DB_SIDECARS),
        "count": 0,
        "fts_count": 0,
        "latest": [],
        "error": None,
    }
    if not db_path.exists():
        return stats

    try:
        conn = sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)
        cur = conn.cursor()
        tables = {r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        if "conversation_summaries" in tables:
            stats["count"] = cur.execute("SELECT COUNT(*) FROM conversation_summaries").fetchone()[0]
            stats["latest"] = cur.execute(
                "SELECT conversation_id, title, last_modified_time FROM conversation_summaries "
                "ORDER BY last_modified_time DESC LIMIT 3"
            ).fetchall()
        if "conversations_fts" in tables:
            stats["fts_count"] = cur.execute("SELECT COUNT(*) FROM conversations_fts").fetchone()[0]
        conn.close()
    except Exception as exc:
        stats["error"] = str(exc)
    return stats


def print_status(targets: Sequence[Tuple[str, Path]]) -> None:
    """Prints consolidated status for all discovered Antigravity storage targets."""
    if not targets:
        print("ℹ️  Tidak ada direktori history Antigravity yang ditemukan (~/.gemini/antigravity*).")
        return

    grand_total_bytes = 0
    for label, base_dir in targets:
        print("=" * 68)
        print(f"📊 ANTIGRAVITY HISTORY STATUS — {label}")
        print("=" * 68)
        print(f"📁 Directory : {base_dir}")
        locked = is_db_locked_by_process(base_dir)
        print(f"🔒 App Lock  : {'ACTIVE (proses Antigravity berjalan)' if locked else 'IDLE (aman di-reset)'}")

        db_stats = query_db_stats(base_dir / DB_NAME)
        grand_total_bytes += int(db_stats["size"])
        if db_stats["exists"]:
            if db_stats["error"]:
                print(f"⚠️  Database  : query error ({db_stats['error']})")
            else:
                print(
                    f"🗄️  Database  : {db_stats['count']} conversations | "
                    f"{db_stats['fts_count']} search index rows | {format_size(int(db_stats['size']))}"
                )
                for cid, title, mtime in db_stats["latest"]:
                    clean_title = (title or "Untitled")[:42]
                    print(f"   🕒 [{cid[:8]}...] {clean_title} ({mtime})")
        else:
            print("🗄️  Database  : Clean (tidak ada)")

        for cache_name in SUMMARY_CACHE_FILES:
            cache_path = base_dir / cache_name
            if cache_path.exists():
                csize = get_path_size(cache_path)
                grand_total_bytes += csize
                print(f"🧩 Hub Cache : {cache_name} ({format_size(csize)})")

        for subdir in (*PER_ID_SUBDIRS, BRAIN_SUBDIR):
            sub_path = base_dir / subdir
            if sub_path.exists():
                items = list(sub_path.iterdir())
                sz = get_path_size(sub_path)
                grand_total_bytes += sz
                print(f"📂 {subdir + '/':<15}: {len(items)} items | {format_size(sz)}")

        hist_path = base_dir / HISTORY_FILE
        if hist_path.exists():
            hsize = get_path_size(hist_path)
            grand_total_bytes += hsize
            try:
                lines = sum(1 for _ in hist_path.open("r", encoding="utf-8", errors="ignore"))
                print(f"📜 Prompt Log: {HISTORY_FILE} ({lines} entries | {format_size(hsize)})")
            except OSError:
                print(f"📜 Prompt Log: {HISTORY_FILE} ({format_size(hsize)})")

    print("=" * 68)
    print(f"💾 Total ukuran history terpakai: {format_size(grand_total_bytes)}")
    print("\n💡 Perintah cepat:")
    print("  clear_history.py --status                  # Cek IDE + CLI")
    print("  clear_history.py --keep 5                  # Sisakan 5 terbaru (+ bersihkan cache)")
    print("  clear_history.py --all --dry-run           # Simulasi reset total")
    print("  clear_history.py --all --clean-prompts     # Reset 0% total (setelah Cmd+Q Antigravity)")


def clean_sqlite_and_caches(
    base_dir: Path,
    keep_n: int,
    keep_ids: Set[str],
    dry_run: bool,
) -> Tuple[Set[str], Set[str]]:
    """Updates conversation_summaries + conversations_fts + removes proto hub caches."""
    db_path = base_dir / DB_NAME
    ids_to_keep: Set[str] = set(keep_ids)
    ids_to_delete: Set[str] = set()

    if db_path.exists():
        conn: Optional[sqlite3.Connection] = sqlite3.connect(str(db_path), timeout=15.0)
        try:
            cur = conn.cursor()
            tables = {r[0] for r in cur.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}

            if "conversation_summaries" in tables:
                if keep_n > 0:
                    rows = cur.execute(
                        "SELECT conversation_id FROM conversation_summaries ORDER BY last_modified_time DESC LIMIT ?",
                        (keep_n,),
                    ).fetchall()
                    ids_to_keep.update(r[0] for r in rows)

                all_ids = {r[0] for r in cur.execute("SELECT conversation_id FROM conversation_summaries").fetchall()}
                ids_to_delete = all_ids - ids_to_keep

                print(f"   📋 DB total: {len(all_ids)} | Keep: {len(ids_to_keep)} | Delete: {len(ids_to_delete)}")
                if not dry_run:
                    if len(ids_to_keep) == 0:
                        conn.close()
                        conn = None
                        for suffix in (DB_NAME, *DB_SIDECARS):
                            p = base_dir / suffix
                            if p.exists():
                                p.unlink()
                        print("   ✨ SQLite DB + WAL/SHM sidecars dihapus total!")
                    else:
                        if ids_to_delete:
                            placeholders = ",".join("?" for _ in ids_to_delete)
                            cur.execute(
                                f"DELETE FROM conversation_summaries WHERE conversation_id IN ({placeholders})",
                                list(ids_to_delete),
                            )
                        if "conversations_fts" in tables and ids_to_keep:
                            keep_placeholders = ",".join("?" for _ in ids_to_keep)
                            cur.execute(
                                f"DELETE FROM conversations_fts WHERE conversation_id NOT IN ({keep_placeholders})",
                                list(ids_to_keep),
                            )
                        conn.commit()
                        try:
                            cur.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                            cur.execute("VACUUM")
                            conn.commit()
                            print("   ✨ Database & FTS index dipangkas + di-VACUUM!")
                        except sqlite3.OperationalError as exc:
                            print(f"   ✨ Database & FTS index dipangkas! (VACUUM ditunda karena DB aktif: {exc})")
        finally:
            if conn is not None:
                conn.close()

    # Invalidate cached protobuf summaries so sidebar refreshes accurately
    for cache_name in SUMMARY_CACHE_FILES:
        cache_path = base_dir / cache_name
        if cache_path.exists():
            if dry_run:
                print(f"   🧪 [DRY-RUN] Akan hapus cache hub: {cache_name}")
            else:
                try:
                    cache_path.unlink()
                    print(f"   🧩 Hub cache dihapus: {cache_name}")
                except OSError as exc:
                    print(f"   ⚠️ Gagal hapus {cache_name}: {exc}")

    return ids_to_keep, ids_to_delete


def clean_per_id_directory(
    dir_path: Path,
    ids_to_keep: Set[str],
    ids_to_delete: Set[str],
    dry_run: bool,
) -> int:
    """Deletes files or directories inside a conversation subdirectory matching deletion policy."""
    if not dir_path.exists():
        return 0
    removed = 0
    wipe_all = len(ids_to_keep) == 0

    for item in dir_path.iterdir():
        stem = extract_conversation_stem(item.name)
        should_delete = (wipe_all or stem in ids_to_delete) and (stem not in ids_to_keep)
        if not should_delete:
            continue
        if dry_run:
            removed += 1
        else:
            try:
                if item.is_dir():
                    shutil.rmtree(item)
                else:
                    item.unlink()
                removed += 1
            except OSError as exc:
                print(f"   ⚠️ Gagal menghapus {item.name}: {exc}")
    return removed


def clean_target(
    label: str,
    base_dir: Path,
    keep_n: int,
    keep_ids: Set[str],
    clean_brain: bool,
    clean_prompts: bool,
    dry_run: bool,
    force: bool,
) -> bool:
    """Cleans a single Antigravity storage target directory. Returns True if executed cleanly."""
    print(f"\n🧹 Memproses target [{label}]: {base_dir}")

    if not dry_run and not force and len(keep_ids) == 0 and keep_n == 0 and is_db_locked_by_process(base_dir):
        print(
            "   ⛔ DIBATALKAN untuk target ini: Antigravity masih aktif berjalan & memegang WAL/cache!\n"
            "      Tutup Antigravity penuh (`Cmd + Q` / keluar `agy`) terlebih dahulu agar reset 100% bersih,\n"
            "      atau jalankan dengan `--keep-current` / `--force` jika memang disengaja."
        )
        return False

    ids_to_keep, ids_to_delete = clean_sqlite_and_caches(base_dir, keep_n, keep_ids, dry_run)

    subdirs_to_clean = list(PER_ID_SUBDIRS)
    if clean_brain:
        subdirs_to_clean.append(BRAIN_SUBDIR)

    for subdir in subdirs_to_clean:
        count = clean_per_id_directory(base_dir / subdir, ids_to_keep, ids_to_delete, dry_run)
        if count > 0 or (base_dir / subdir).exists():
            prefix = "🧪 [DRY-RUN] Akan dibersihkan" if dry_run else "🗑️  Dibersihkan"
            print(f"   {prefix} ({subdir}/): {count} entries")

    hist_file = base_dir / HISTORY_FILE
    if clean_prompts and hist_file.exists():
        if dry_run:
            print(f"   🧪 [DRY-RUN] Akan hapus {HISTORY_FILE}")
        else:
            try:
                hist_file.unlink()
                print(f"   ✨ {HISTORY_FILE} berhasil dihapus!")
            except OSError as exc:
                print(f"   ⚠️ Gagal hapus {HISTORY_FILE}: {exc}")
    return True


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Antigravity IDE & CLI Conversation History Cleaner (Core v2.0)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("-s", "--status", action="store_true", help="Tampilkan status history IDE & CLI beserta ukuran disk")
    parser.add_argument("-a", "--all", action="store_true", help="Hapus seluruh riwayat percakapan (reset ke 0)")
    parser.add_argument("-k", "--keep", type=int, default=0, help="Pertahankan N percakapan terbaru, hapus sisanya")
    parser.add_argument("--keep-current", action="store_true", help="Lindungi percakapan aktif agar tidak terhapus")
    parser.add_argument("--current-id", type=str, default="", help="UUID percakapan aktif yang dilindungi")
    parser.add_argument("--no-brain", action="store_true", help="Jangan hapus folder brain/ (transcript & artifacts)")
    parser.add_argument("--clean-prompts", action="store_true", help="Hapus juga history prompt CLI (history.jsonl)")
    parser.add_argument("--dry-run", action="store_true", help="Simulasikan pembersihan tanpa menghapus file nyata")
    parser.add_argument("--force", action="store_true", help="Paksa bersih meski proses Antigravity masih aktif (berisiko cache kembali)")
    parser.add_argument("--target", choices=("both", "ide", "cli", "auto"), default="both", help="Pilih target: both (default), ide, atau cli")
    parser.add_argument("--dir", type=str, default="", help="Override path direktori target secara eksplisit")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    targets = resolve_target_dirs(target=args.target, explicit_dir=args.dir)

    if args.status or (not args.all and args.keep <= 0 and not args.dry_run):
        print_status(targets)
        return 0

    if not targets:
        print("ℹ️  Tidak ada direktori history Antigravity yang ditemukan.")
        return 0

    keep_ids: Set[str] = set()
    if args.keep_current or args.current_id:
        active_id = args.current_id or os.environ.get("ANTIGRAVITY_CONVERSATION_ID", "").strip()
        if active_id:
            keep_ids.add(active_id)
            print(f"🛡️  Melindungi sesi aktif: {active_id}")
        elif args.keep_current:
            print("⚠️  ANTIGRAVITY_CONVERSATION_ID tidak ditemukan di environment; berikan --current-id <uuid> agar sesi aktif terlindungi.")

    if args.dry_run:
        print("\n⚠️  [DRY-RUN MODE]: Simulasi aktif — tidak ada file yang dimodifikasi.")

    all_ok = True
    for label, base_dir in targets:
        ok = clean_target(
            label=label,
            base_dir=base_dir,
            keep_n=args.keep,
            keep_ids=keep_ids,
            clean_brain=not args.no_brain,
            clean_prompts=args.clean_prompts,
            dry_run=args.dry_run,
            force=args.force,
        )
        all_ok = all_ok and ok

    print("\n✅ Proses selesai!" if all_ok else "\n⚠️  Sebagian target dilewati karena Antigravity masih berjalan.")
    return 0 if all_ok else 2


if __name__ == "__main__":
    sys.exit(main())
