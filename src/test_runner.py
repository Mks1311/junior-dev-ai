"""
test_runner.py — writes a generated test file to disk and runs it with the
correct tool for that language (pytest for .py, Jest for .js/.ts, go test for .go).
"""

import subprocess
from pathlib import Path
from language_config import get_config


def derive_test_path(source_filepath: str) -> str:
    """Name the test file using each language's own convention
    (test_foo.py, foo.test.js, foo_test.go, etc.)."""
    config = get_config(source_filepath)
    return str(config["test_path"](Path(source_filepath)))


def run_test_file(test_code: str, test_filepath: str, timeout: int = 60) -> dict:
    """Write test_code to disk and run it with the right tool for its language."""
    Path(test_filepath).write_text(test_code, encoding="utf-8")
    config = get_config(test_filepath)
    cmd = config["run_cmd"](test_filepath)

    try:
        result = subprocess.run(
            cmd, capture_output=True, text=True, timeout=timeout,
        )
        return {
            "passed": result.returncode == 0,
            "output": result.stdout + result.stderr,
        }
    except subprocess.TimeoutExpired:
        return {
            "passed": False,
            "output": f"Test run timed out after {timeout}s (possible infinite loop).",
        }
    except FileNotFoundError as e:
        return {
            "passed": False,
            "output": f"Couldn't run '{cmd[0]}' — is it installed? ({e})",
        }