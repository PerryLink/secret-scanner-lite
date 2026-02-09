from secret_scanner.core.models import ScanResult
from secret_scanner.outputs.console import ConsoleReporter


def test_console_reporter_report_clean() -> None:
    reporter = ConsoleReporter()
    message = reporter.report(ScanResult(total_files=1, scanned_files=1, matches=[], scan_time=0.1))
    assert "未发现敏感信息" in message
