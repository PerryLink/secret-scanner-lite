"""JSON 输出。"""

from __future__ import annotations

import json
from dataclasses import asdict

from secret_scanner.core.models import ScanResult
from secret_scanner.plugins.base import ReporterPlugin


class JSONReporter(ReporterPlugin):
    def report(self, result: ScanResult) -> str:
        payload = {
            "total_files": result.total_files,
            "scanned_files": result.scanned_files,
            "scan_time": result.scan_time,
            "has_secrets": result.has_secrets,
            "matches": [
                {
                    **asdict(match),
                    "file_path": str(match.file_path),
                }
                for match in result.matches
            ],
        }
        return json.dumps(payload, ensure_ascii=False, indent=2)
