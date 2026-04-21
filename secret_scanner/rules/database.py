"""数据库连接串规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class DatabaseURLRule(RulePlugin):
    @property
    def name(self) -> str:
        return "Database URL"

    @property
    def description(self) -> str:
        return "检测包含凭据的数据库连接串"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [
            re.compile(
                r"\b(?:postgres(?:ql)?|mysql|mongodb|redis)://[^\s:@/]+:[^\s@/]+@[^\s]+",
                re.IGNORECASE,
            ),
        ]
