from pathlib import Path

from secret_scanner.core.models import Match, ScanResult
from secret_scanner.outputs.html import HTMLReporter


def test_html_reporter_returns_html() -> None:
    reporter = HTMLReporter()
    html = reporter.report(ScanResult(total_files=1, scanned_files=1, matches=[], scan_time=0.1))
    assert html.startswith("<html>")


def test_html_reporter_escapes_match_content() -> None:
    reporter = HTMLReporter()
    match = Match(
        file_path=Path("a<b.py"),
        line_number=1,
        line_content="secret",
        matched_text="<script>alert(1)</script>",
        rule_name="Rule <&>",
        start_pos=0,
        end_pos=1,
    )
    result = ScanResult(
        total_files=1,
        scanned_files=1,
        matches=[match],
        scan_time=0.1,
    )

    html = reporter.report(result)

    assert "<script>" not in html
    assert "&lt;script&gt;" in html
    assert "Rule &lt;&amp;&gt;" in html
