"""
detect_tests.py — checks whether a repository already has test files.

Used by JDAi to decide: review-mode (write tests for a diff) vs
bootstrap-mode (repo has no tests, write tests for everything).

Usage:
    python detect_tests.py /path/to/repo
"""

import os
import sys
from pathlib import Path
from constants import IGNORE_DIRS, TEST_DIR_NAMES, TEST_FILE_PATTERNS, TEST_CONFIG_FILES



def has_tests(repo_path: str) -> bool:
    """Return True if the repo already contains test files."""
    root = Path(repo_path)

    for dirpath, dirnames, filenames in os.walk(root):
        # prune ignored dirs in-place so os.walk skips descending into them
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]

        current_dir = Path(dirpath)

        # Signal 1: a directory literally named test(s)/spec(s) with files inside
        if current_dir.name.lower() in TEST_DIR_NAMES and filenames:
            return True

        # Signal 2: individual files matching test naming conventions
        for pattern in TEST_FILE_PATTERNS:
            if any(Path(f).match(pattern) for f in filenames):
                return True

    return False


def find_test_config(repo_path: str) -> str | None:
    """Return the name of a test config file if one exists (weaker signal)."""
    root = Path(repo_path)
    for config_name in TEST_CONFIG_FILES:
        if (root / config_name).exists():
            return config_name
    return None


if __name__ == "__main__":
    repo = sys.argv[1] if len(sys.argv) > 1 else "."

    if has_tests(repo):
        print(f"Tests found in {repo} — run in review mode.")
    else:
        config = find_test_config(repo)
        if config:
            print(
                f"No test files found, but {config} exists — repo may be "
                f"set up for tests with none written yet. Bootstrap mode recommended."
            )
        else:
            print(f"No tests or test config found in {repo} — bootstrap mode.")