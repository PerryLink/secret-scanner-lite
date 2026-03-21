from secret_scanner.rules.stripe import StripeKeysRule


def test_stripe_rule_matches_keys() -> None:
    rule = StripeKeysRule()
    assert any(pattern.search("sk_live_0123456789abcdef") for pattern in rule.patterns)
    assert any(pattern.search("pk_test_0123456789abcdef") for pattern in rule.patterns)
    assert not any(pattern.search("stripe_key") for pattern in rule.patterns)
