from secret_scanner.rules.generic import GenericAPIKeyRule


def test_generic_rule_matches_assignment() -> None:
    rule = GenericAPIKeyRule()
    text = 'api_key = "supersecretvalue"'
    assert any(pattern.search(text) for pattern in rule.patterns)
