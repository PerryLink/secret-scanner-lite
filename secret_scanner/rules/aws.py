"""AWS 密钥规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class AWSKeysRule(RulePlugin):
    @property
    def name(self) -> str:
        return "AWS Keys"

    @property
    def description(self) -> str:
        return "检测 AWS Access Key 与 Secret Key"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [
            re.compile(r"(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA)[A-Z0-9]{16}"),
            re.compile(r"(?i)(?:aws)?_?secret_?(?:access)?_?key['\"]?\s*[:=]\s*['\"]?([a-z0-9/+=]{40})['\"]?"),
        ]
