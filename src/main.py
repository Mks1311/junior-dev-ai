# src/main.py
import sys
from github_client import get_changed_files
from utils.file_filter import filter_source_files
from test_writer import write_test_for_file, fix_test_for_file
from test_runner import derive_test_path, run_test_file

MAX_RETRIES = 2


def main(repo_path="."):
    print("repo_path", repo_path)
    changed_files = get_changed_files(repo_path)
    print("changed_files", changed_files)
    files_to_test = filter_source_files(changed_files, repo_path=repo_path)
    print("files_to_test", files_to_test)

    if not files_to_test:
        print("No source files changed that need tests — nothing to do.")
        return []

    results = []
    for filepath in files_to_test:
        test_filepath = derive_test_path(filepath)
        test_code = write_test_for_file(filepath)

        for attempt in range(MAX_RETRIES + 1):
            result = run_test_file(test_code, test_filepath)
            if result["passed"]:
                break
            if attempt < MAX_RETRIES:
                test_code = fix_test_for_file(filepath, test_code, result["output"])

        results.append({"file": filepath, "test_file": test_filepath, **result})

    print(results)  # posting to the PR comes next
    return results


if __name__ == "__main__":
    target_repo = sys.argv[1] if len(sys.argv) > 1 else "."
    main(target_repo)