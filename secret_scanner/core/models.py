"""数据模型定义。"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Match:
    """单个敏感信息匹配结果。"""

    file_path: Path
    line_number: int
    line_content: str
    matched_text: str
    rule_name: str
    start_pos: int
    end_pos: int


@dataclass
class ScanResult:
    """扫描结果汇总。"""

    total_files: int
    scanned_files: int
    matches: list[Match]
    scan_time: float

    @property
    def has_secrets(self) -> bool:
        return len(self.matches) > 0
