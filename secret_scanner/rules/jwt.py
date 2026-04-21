"""JWT Token 规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class JWTTokenRule(RulePlugin):
    @property
    def name(self) -> str:
        return "JWT Token"

    @property
    def description(self) -> str:
        return "检测疑似 JWT token"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [re.compile(r"\beyJ[A-Za-z0-9_-]+\.[A-Za-z0-9._-]+\.[A-Za-z0-9._-]+\b")]
