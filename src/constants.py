IGNORE_DIRS = {
    ".git", "node_modules", "venv", ".venv", "__pycache__",
    "dist", "build", "migrations",
}

IGNORE_FILES = {
    "package-lock.json", "yarn.lock", "pnpm-lock.yaml",
    "poetry.lock", "Pipfile.lock", "Cargo.lock", "Gemfile.lock",
    "go.sum",
}

# Common test file naming conventions across languages
TEST_FILE_PATTERNS = [
    "test_*.py", "*_test.py",        # Python (pytest)
    "*.test.js", "*.spec.js",        # JavaScript
    "*.test.ts", "*.spec.ts",        # TypeScript
    "*_test.go",                     # Go
    "*Test.java", "*Tests.java",     # Java
]

TEST_DIR_NAMES = {"test", "tests", "__tests__", "spec", "specs"}

# Config files that imply a test setup exists, even if no tests written yet
TEST_CONFIG_FILES = {
    "pytest.ini", "setup.cfg", "pyproject.toml",   # Python
    "jest.config.js", "jest.config.ts",            # JS/TS
    "vitest.config.js", "vitest.config.ts",
}

SOURCE_EXTENSIONS = {".py", ".js", ".ts", ".go", ".java"}

# Files with fewer than this many real (non-blank, non-comment) lines
# are skipped — not worth an LLM call for a constants file etc.
MIN_LINES = 5