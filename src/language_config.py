"""
language_config.py — single source of truth for "what does this extension mean":
what language it is, what test framework to use, how to name the test file,
and what command runs it. Everything else imports from here instead of
guessing per-file, so language handling can't drift out of sync.
"""

from pathlib import Path

LANGUAGE_CONFIG = {
    ".py": {
        "language": "Python",
        "framework": "pytest",
        "test_path": lambda p: p.with_name(f"test_{p.name}"),
        "run_cmd": lambda test_path: ["python", "-m", "pytest", str(test_path), "-v", "--tb=short"],
    },
    ".js": {
        "language": "JavaScript",
        "framework": "Jest",
        "test_path": lambda p: p.with_name(f"{p.stem}.test{p.suffix}"),
        "run_cmd": lambda test_path: ["npx", "jest", str(test_path), "--no-coverage"],
    },
    ".ts": {
        "language": "TypeScript",
        "framework": "Jest",
        "test_path": lambda p: p.with_name(f"{p.stem}.test{p.suffix}"),
        "run_cmd": lambda test_path: ["npx", "jest", str(test_path), "--no-coverage"],
    },
    ".go": {
        "language": "Go",
        "framework": "the standard `testing` package",
        "test_path": lambda p: p.with_name(f"{p.stem}_test{p.suffix}"),
        "run_cmd": lambda test_path: ["go", "test", str(test_path)],
    },
}


def get_config(filepath: str) -> dict:
    ext = Path(filepath).suffix
    config = LANGUAGE_CONFIG.get(ext)
    if config is None:
        raise ValueError(f"No language config for extension '{ext}' ({filepath})")
    return config