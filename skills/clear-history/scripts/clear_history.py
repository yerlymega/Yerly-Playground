#!/usr/bin/env python3
"""
Skill Entrypoint Wrapper for Antigravity CLI History & Resume Database Pruner / Cleaner.
Delegates execution to the canonical SSOT at tools/clear_history.py.
"""
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[3]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from tools.clear_history import main  # noqa: E402

if __name__ == "__main__":
    main()
