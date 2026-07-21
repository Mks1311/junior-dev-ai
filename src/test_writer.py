"""
test_writer.py — given a source file, asks the LLM to write a test file for it,
in the correct language/framework for that file's extension.
"""

from pathlib import Path
from llm_client import call_llm
from language_config import get_config

WRITE_PROMPT = """You are a senior engineer writing unit tests.

File: {filepath}
Language: {language}
Test framework: {framework}

Source code:
```
{source_code}
```

Write a complete, runnable {framework} test file for this code, in {language}.
Assume the test file sits alongside the source file, so import/require accordingly.
Output ONLY the test code — no explanation, no markdown code fences, and do not
switch to a different language or framework than the one specified above.
"""

# Used when a previous attempt's tests failed to run — feeds the error back
FIX_PROMPT = """The test file below failed when run against the source code.

Source file: {filepath}
Language: {language}
Test framework: {framework}

Source code:
```
{source_code}
```

Test code that failed:
```
{test_code}
```

Error output:
```
{error_output}
```

Fix the test file so it runs correctly. Keep it in {language} using {framework}.
Output ONLY the corrected test code — no explanation, no markdown code fences.
"""


def write_test_for_file(filepath: str) -> str:
    """Generate an initial test file for the given source file."""
    config = get_config(filepath)
    source_code = Path(filepath).read_text(encoding="utf-8", errors="ignore")
    prompt = WRITE_PROMPT.format(
        filepath=filepath,
        language=config["language"],
        framework=config["framework"],
        source_code=source_code,
    )
    return _strip_markdown_fences(call_llm(prompt))


def fix_test_for_file(filepath: str, test_code: str, error_output: str) -> str:
    """Ask the LLM to repair a test file that failed to run."""
    config = get_config(filepath)
    source_code = Path(filepath).read_text(encoding="utf-8", errors="ignore")
    prompt = FIX_PROMPT.format(
        filepath=filepath,
        language=config["language"],
        framework=config["framework"],
        source_code=source_code,
        test_code=test_code,
        error_output=error_output,
    )
    return _strip_markdown_fences(call_llm(prompt))


def _strip_markdown_fences(text: str) -> str:
    """LLMs often wrap code in ```python ... ``` even when told not to — strip it."""
    text = text.strip()
    if text.startswith("```"):
        lines = text.split("\n")
        lines = lines[1:]  # drop opening fence (and language tag)
        if lines and lines[-1].strip().startswith("```"):
            lines = lines[:-1]  # drop closing fence
        text = "\n".join(lines)
    return text.strip()