"""
github_client.py — figures out which files changed in the current PR
by diffing against the base branch. Runs inside a `pull_request` GitHub
Action, where GITHUB_BASE_REF is set automatically.
"""

import os
import subprocess


def get_changed_files(repo_path: str = ".") -> list[str]:
    """Return file paths changed vs. the PR's base branch."""
    base_ref = os.environ.get("GITHUB_BASE_REF") or "main"
    print("base_ref", base_ref)
    if not base_ref:
        raise RuntimeError(
            "GITHUB_BASE_REF not set — this must run inside a pull_request Action "
            "(or set it manually for local testing, e.g. GITHUB_BASE_REF=main)."
        )

    # base branch isn't fetched by default with a shallow checkout — pull it in
    subprocess.run(
        ["git", "fetch", "origin", base_ref],
        cwd=repo_path, check=True, capture_output=True,
    )

    result = subprocess.run(
        ["git", "diff", "--name-only", f"origin/{base_ref}...HEAD"],
        cwd=repo_path, capture_output=True, text=True, check=True,
    )

    print("result", result)

    return [f for f in result.stdout.strip().split("\n") if f]