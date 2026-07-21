"""
file_filter.py — walks a repo and returns the list of source files
worth writing tests for (used by bootstrap mode).
"""
import logging
import os
from pathlib import Path
from constants import IGNORE_DIRS, SOURCE_EXTENSIONS, IGNORE_FILES, MIN_LINES

logger = logging.getLogger("file_filter")
logging.basicConfig(level=logging.INFO, format="%(name)s: %(message)s")


def filter_source_files(filepaths: list[str], repo_path: str = ".") -> list[str]:
    """Apply the same rules as get_source_files, but to an explicit list —
    used in review mode to filter the PR's changed files down to files
    worth writing tests for.
 
    `filepaths` come from `git diff --name-only`, which returns paths
    relative to the repo root — NOT relative to wherever this script is
    running from. So each one is resolved against repo_path before any
    existence/content check, and the resolved path is what gets returned
    (test_writer/test_runner need a path that actually opens from cwd).
    """
    kept = []
    for filepath in filepaths:
        path = Path(repo_path) / filepath
        logger.info(f"path: {path}")
        logger.info(f"path.exists(): {path.exists()}")
 
        if path.name in IGNORE_FILES:
            logger.info(f"SKIP {filepath} — generated/lock file")
            continue
        if path.suffix not in SOURCE_EXTENSIONS:
            logger.info(f"SKIP {filepath} — extension '{path.suffix}' not in SOURCE_EXTENSIONS")
            continue
        if any(part in IGNORE_DIRS for part in path.parts):
            logger.info(f"SKIP {filepath} — inside an ignored directory")
            continue
        if _is_test_file(path):
            logger.info(f"SKIP {filepath} — looks like a test file already")
            continue
        if not path.exists():
            logger.info(f"SKIP {filepath} — file no longer exists (deleted in this diff)")
            continue
        if _is_trivial(path):
            logger.info(f"SKIP {filepath} — fewer than {MIN_LINES} real lines, not worth testing")
            continue
 
        logger.info(f"KEEP {path}")
        kept.append(str(path))
 
    return kept
 
 
def get_source_files(repo_path: str) -> list[str]:
    """Return source file paths worth writing tests for."""
    source_files = []
    root = Path(repo_path)
 
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
 
        for filename in filenames:
            filepath = Path(dirpath) / filename
 
            if filepath.suffix not in SOURCE_EXTENSIONS:
                continue
            if _is_test_file(filepath):
                continue
            if _is_trivial(filepath):
                continue
 
            source_files.append(str(filepath))
 
    return source_files
 
 
def _is_test_file(filepath: Path) -> bool:
    name = filepath.name.lower()
    return (
        name.startswith("test_")
        or name.endswith("_test.py")
        or name.endswith("_test.go")
        or ".test." in name
        or ".spec." in name
    )
 
 
def _is_trivial(filepath: Path) -> bool:
    """Skip files that are mostly blank/comments — not enough logic to test."""
    try:
        with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
            real_lines = [
                line for line in f.readlines()
                if line.strip() and not line.strip().startswith(("#", "//"))
            ]
        return len(real_lines) < MIN_LINES
    except OSError:
        # unreadable file (binary, permissions, etc.) — skip it
        return True