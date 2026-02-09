import os
import stat
from pathlib import Path

from secret_scanner.core.git_hooks import GitHookManager


def test_install_and_uninstall_hook(tmp_path: Path) -> None:
    git_dir = tmp_path / ".git"
    git_dir.mkdir()
    manager = GitHookManager(tmp_path)
    manager.install_hook()
    assert manager.is_installed() is True
    if os.name != "nt":
        assert manager.hook_path.stat().st_mode & stat.S_IXUSR
    manager.uninstall_hook()
    assert manager.is_installed() is False
