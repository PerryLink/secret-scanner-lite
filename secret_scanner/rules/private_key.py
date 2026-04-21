"""私钥规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class PrivateKeyRule(RulePlugin):
    @property
    def name(self) -> str:
        return "Private Key"

    @property
    def description(self) -> str:
        return "检测 PEM 私钥头"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [
            re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |)PRIVATE KEY-----"),
        ]
