"""Git hook 管理。"""

from __future__ import annotations

from pathlib import Path


class GitHookManager:
    def __init__(self, repo_path: Path | None = None) -> None:
        self.repo_path = repo_path or Path.cwd()
        self.hooks_dir = self.repo_path / ".git" / "hooks"
        self.hook_path = self.hooks_dir / "pre-commit"

    def is_git_repo(self) -> bool:
        return (self.repo_path / ".git").exists()

    def install_hook(self, hook_type: str = "pre-commit") -> None:
        if hook_type != "pre-commit":
            raise ValueError("当前仅支持 pre-commit")
        if not self.is_git_repo():
            raise ValueError("当前目录不是 Git 仓库")
        self.hooks_dir.mkdir(parents=True, exist_ok=True)
        script = "#!/usr/bin/env bash\npython -m secret_scanner scan --git-staged\n"
        self.hook_path.write_text(script, encoding="utf-8")
        self.hook_path.chmod(0o755)

    def uninstall_hook(self, hook_type: str = "pre-commit") -> None:
        if hook_type != "pre-commit":
            raise ValueError("当前仅支持 pre-commit")
        if self.hook_path.exists():
            self.hook_path.unlink()

    def is_installed(self) -> bool:
        return self.hook_path.exists()
