"""HTML 输出。"""

from __future__ import annotations

import html

from secret_scanner.core.models import ScanResult
from secret_scanner.plugins.base import ReporterPlugin


class HTMLReporter(ReporterPlugin):
    def report(self, result: ScanResult) -> str:
        items = "".join(
            (
                f"<li><strong>{html.escape(match.rule_name)}</strong> "
                f"{html.escape(str(match.file_path))}:{match.line_number} - "
                f"<code>{html.escape(match.matched_text)}</code></li>"
            )
            for match in result.matches
        )
        return (
            "<html><body>"
            f"<h1>Secret Scanner Report</h1><p>Scanned: {result.scanned_files}</p><ul>{items}</ul>"
            "</body></html>"
        )
