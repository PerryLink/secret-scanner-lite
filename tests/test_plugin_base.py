import re
from pathlib import Path

from secret_scanner.core.models import Match, ScanResult
from secret_scanner.plugins.base import ReporterPlugin, RulePlugin


class TestRulePlugin(RulePlugin):
    @property
    def name(self) -> str:
        return "Test Rule"

    @property
    def description(self) -> str:
        return "A test rule"

    @property
    def patterns(self) -> list[re.Pattern[str]]:
        return [re.compile(r"secret")]


class TestReporterPlugin(ReporterPlugin):
    def report(self, result: ScanResult) -> str:
        return f"Found {len(result.matches)} secrets"


def test_rule_plugin_interface() -> None:
    plugin = TestRulePlugin()
    assert plugin.name == "Test Rule"
    assert plugin.description == "A test rule"
    assert len(plugin.patterns) == 1


def test_rule_plugin_validate_match_default() -> None:
    plugin = TestRulePlugin()
    match = Match(Path("test.py"), 1, "secret", "secret", "Test", 0, 6)
    assert plugin.validate_match(match) is True


def test_reporter_plugin_interface() -> None:
    plugin = TestReporterPlugin()
    result = ScanResult(total_files=1, scanned_files=1, matches=[], scan_time=0.1)
    assert plugin.report(result) == "Found 0 secrets"


def test_reporter_plugin_interactive_confirm_default() -> None:
    plugin = TestReporterPlugin()
    assert plugin.interactive_confirm([]) is False
