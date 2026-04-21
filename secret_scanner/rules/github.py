"""GitHub Token 规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class GitHubTokenRule(RulePlugin):
    @property
    def name(self) -> str:
        return "GitHub Token"

    @property
    def description(self) -> str:
        return "检测 GitHub Personal Access Token 与其他 GitHub token"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [re.compile(r"\bgh[pousr]_[A-Za-z0-9]{36,255}\b")]
