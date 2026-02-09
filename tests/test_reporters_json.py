import json

from secret_scanner.core.models import ScanResult
from secret_scanner.outputs.json import JSONReporter


def test_json_reporter_returns_json() -> None:
    reporter = JSONReporter()
    raw = reporter.report(ScanResult(total_files=1, scanned_files=1, matches=[], scan_time=0.1))
    data = json.loads(raw)
    assert data["has_secrets"] is False
