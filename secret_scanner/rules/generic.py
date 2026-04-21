"""通用 API Key 规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class GenericAPIKeyRule(RulePlugin):
    @property
    def name(self) -> str:
        return "Generic API Key"

    @property
    def description(self) -> str:
        return "检测常见 api_key / secret_key 赋值模式"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [re.compile(r"(?i)\b(?:api|secret|access)[_-]?key\b\s*[:=]\s*['\"][^'\"]{8,}['\"]")]
