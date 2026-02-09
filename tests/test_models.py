from pathlib import Path

from secret_scanner.core.models import Match, ScanResult


def test_match_creation() -> None:
    match = Match(
        file_path=Path("test.py"),
        line_number=10,
        line_content="api_key = 'secret'",
        matched_text="secret",
        rule_name="Generic API Key",
        start_pos=10,
        end_pos=16,
    )
    assert match.file_path == Path("test.py")
    assert match.line_number == 10
    assert match.rule_name == "Generic API Key"


def test_scan_result_has_secrets() -> None:
    match = Match(
        file_path=Path("test.py"),
        line_number=10,
        line_content="api_key = 'secret'",
        matched_text="secret",
        rule_name="Test",
        start_pos=10,
        end_pos=16,
    )
    result = ScanResult(total_files=5, scanned_files=5, matches=[match], scan_time=0.5)
    assert result.has_secrets is True


def test_scan_result_no_secrets() -> None:
    result = ScanResult(total_files=5, scanned_files=5, matches=[], scan_time=0.5)
    assert result.has_secrets is False
