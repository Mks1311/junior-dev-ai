# src/main.py
from utils.detect_tests import has_tests
import os
print("cwd:", os.getcwd())
print("contents:", os.listdir("."))

def main(repo_path="."):
    if has_tests(repo_path):
        print("Tests found — running review mode")
        print("run_review_mode(repo_path):")
    else:
        print("No tests found — running bootstrap mode")
        print("run_bootstrap_mode(repo_path):")

if __name__ == "__main__":
    main()