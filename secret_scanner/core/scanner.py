"""扫描引擎。"""

from __future__ import annotations

import re
import time
from pathlib import Path

from secret_scanner.core.models import Match, ScanResult
from secret_scanner.plugins.base import RulePlugin
from secret_scanner.plugins.loader import PluginLoader
from secret_scanner.utils.file_utils import iter_text_files, read_text_file


class _CustomPatternRule(RulePlugin):
    def __init__(self, index: int, pattern: str, compiled: re.Pattern[str]) -> None:
        self._index = index
        self._pattern = pattern
        self._compiled = compiled

    @property
    def name(self) -> str:
        return f"Custom Pattern {self._index}"

    @property
    def description(self) -> str:
        return f"用户自定义规则: {self._pattern}"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [self._compiled]


class ScannerEngine:
    def __init__(self, rules: list[RulePlugin] | None = None) -> None:
        self._rules = rules

    def load_rules(self) -> list[RulePlugin]:
        if self._rules is None:
            self._rules = PluginLoader().load_rule_plugins()
        return self._rules

    def apply_custom_patterns(self, patterns: list[str] | None) -> list[RulePlugin]:
        custom_rules: list[RulePlugin] = []
        if not patterns:
            return custom_rules
        for idx, pattern in enumerate(patterns, start=1):
            compiled = re.compile(pattern)
            custom_rules.append(_CustomPatternRule(idx, pattern, compiled))
        return custom_rules

    def scan_content(
        self,
        content: str,
        filename: str,
        rules: list[RulePlugin] | None = None,
    ) -> list[Match]:
        matches: list[Match] = []
        active_rules = rules if rules is not None else self.load_rules()
        lines = content.splitlines()
        for line_number, line in enumerate(lines, start=1):
            for rule in active_rules:
                for pattern in rule.patterns:
                    for hit in pattern.finditer(line):
                        match = Match(
                            file_path=Path(filename),
                            line_number=line_number,
                            line_content=line,
                            matched_text=hit.group(0),
                            rule_name=rule.name,
                            start_pos=hit.start(),
                            end_pos=hit.end(),
                        )
                        if rule.validate_match(match):
                            matches.append(match)
        return matches

    def scan_files(self, paths: list[Path], custom_patterns: list[str] | None = None) -> ScanResult:
        start = time.perf_counter()
        rules = [*self.load_rules(), *self.apply_custom_patterns(custom_patterns)]
        all_files: list[Path] = []
        for path in paths:
            all_files.extend(iter_text_files(path))
        matches: list[Match] = []
        for path in all_files:
            content = read_text_file(path)
            matches.extend(self.scan_content(content, str(path), rules))
        return ScanResult(
            total_files=len(all_files),
            scanned_files=len(all_files),
            matches=matches,
            scan_time=time.perf_counter() - start,
        )
