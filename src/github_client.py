from pathlib import path

repo_root = Path.cwd()

for file in repo_root.rglob("*"):
    if file.is_file():
        print(file.relative_to(repo_root))