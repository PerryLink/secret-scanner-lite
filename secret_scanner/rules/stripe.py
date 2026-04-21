"""Stripe 密钥规则。"""

from __future__ import annotations

import re

from secret_scanner.plugins.base import RulePlugin


class StripeKeysRule(RulePlugin):
    @property
    def name(self) -> str:
        return "Stripe Keys"

    @property
    def description(self) -> str:
        return "检测 Stripe secret/publishable keys"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [
            re.compile(r"\bsk_(?:live|test)_[0-9A-Za-z]{16,}\b"),
            re.compile(r"\bpk_(?:live|test)_[0-9A-Za-z]{16,}\b"),
        ]
