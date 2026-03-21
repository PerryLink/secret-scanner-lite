from pathlib import Path

from secret_scanner.core.scanner import ScannerEngine


def test_scan_files_detects_secrets() -> None:
    engine = ScannerEngine()
    result = engine.scan_files([Path("tests/fixtures/sample_with_secrets.py")])
    assert result.has_secrets is True
    assert len(result.matches) >= 2


def test_scan_files_clean_file() -> None:
    engine = ScannerEngine()
    result = engine.scan_files([Path("tests/fixtures/sample_clean.py")])
    assert result.has_secrets is False


def test_scan_content_supports_custom_pattern() -> None:
    engine = ScannerEngine(rules=[])
    result = engine.scan_files([Path("tests/fixtures/sample_clean.py")], custom_patterns=[r"world"])
    assert result.has_secrets is True


def test_custom_patterns_keep_independent_patterns() -> None:
    engine = ScannerEngine(rules=[])
    rules = engine.apply_custom_patterns([r"alpha", r"beta"])

    assert [rule.name for rule in rules] == ["Custom Pattern 1", "Custom Pattern 2"]
    assert [rule.patterns[0].pattern for rule in rules] == ["alpha", "beta"]

    matches = engine.scan_content("alpha beta", "sample.txt", rules=rules)
    assert {match.rule_name for match in matches} == {
        "Custom Pattern 1",
        "Custom Pattern 2",
    }
