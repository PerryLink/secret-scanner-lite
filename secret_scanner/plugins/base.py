"""插件抽象基类。"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod

from secret_scanner.core.models import Match, ScanResult


class RulePlugin(ABC):
    """规则插件基类。"""

    @property
    @abstractmethod
    def name(self) -> str:
        """规则名称。"""

    @property
    @abstractmethod
    def description(self) -> str:
        """规则描述。"""

    @property
    @abstractmethod
    def patterns(self) -> list[re.Pattern[str]]:
        """正则表达式模式列表。"""

    def validate_match(self, match: Match) -> bool:
        """二次验证，默认直接通过。"""
        return True


class ReporterPlugin(ABC):
    """输出插件基类。"""

    @abstractmethod
    def report(self, result: ScanResult) -> str:
        """生成报告文本。"""

    def interactive_confirm(self, matches: list[Match]) -> bool:
        """交互式确认，默认不允许继续。"""
        return False
