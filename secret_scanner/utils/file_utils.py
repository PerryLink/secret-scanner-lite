"""文件工具。"""

from __future__ import annotations

import subprocess
from pathlib import Path

TEXT_EXTENSIONS = {
    ".py",
    ".txt",
    ".env",
    ".ini",
    ".cfg",
    ".yaml",
    ".yml",
    ".json",
    ".toml",
    ".md",
}


def iter_text_files(base_path: Path) -> list[Path]:
    if base_path.is_file():
        return [base_path]
    return [
        path
        for path in base_path.rglob("*")
        if path.is_file()
        and ".git" not in path.relative_to(base_path).parts
        and (path.suffix.lower() in TEXT_EXTENSIONS or not path.suffix)
    ]


def read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def get_git_staged_files(repo_path: Path) -> list[Path]:
    result = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"],
        cwd=repo_path,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        return []
    return [repo_path / name for name in result.stdout.split("\0") if name]
