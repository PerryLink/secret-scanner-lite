from pathlib import Path

from secret_scanner.utils.file_utils import iter_text_files, read_text_file


def test_iter_text_files_returns_python_files(tmp_path: Path) -> None:
    sample = tmp_path / "a.py"
    sample.write_text("print('ok')", encoding="utf-8")
    files = iter_text_files(tmp_path)
    assert sample in files


def test_read_text_file_reads_utf8(tmp_path: Path) -> None:
    sample = tmp_path / "a.txt"
    sample.write_text("hello", encoding="utf-8")
    assert read_text_file(sample) == "hello"


def test_iter_text_files_ignores_git_metadata(tmp_path: Path) -> None:
    sample = tmp_path / "a.py"
    sample.write_text("print('ok')", encoding="utf-8")
    git_dir = tmp_path / ".git"
    git_dir.mkdir()
    (git_dir / "config").write_text("secret", encoding="utf-8")

    files = iter_text_files(tmp_path)

    assert files == [sample]
