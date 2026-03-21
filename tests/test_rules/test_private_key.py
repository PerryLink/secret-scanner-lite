from secret_scanner.rules.private_key import PrivateKeyRule


def test_private_key_rule_matches_pem_header() -> None:
    rule = PrivateKeyRule()
    assert any(pattern.search("-----BEGIN PRIVATE KEY-----") for pattern in rule.patterns)
    assert not any(pattern.search("PRIVATE KEY PLACEHOLDER") for pattern in rule.patterns)
