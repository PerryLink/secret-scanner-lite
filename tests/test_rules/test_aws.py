from secret_scanner.rules.aws import AWSKeysRule


def test_aws_rule_properties() -> None:
    rule = AWSKeysRule()
    assert rule.name == "AWS Keys"
    assert "AWS" in rule.description
    assert len(rule.patterns) == 2


def test_aws_access_key_pattern() -> None:
    rule = AWSKeysRule()
    assert any(pattern.search("AKIAIOSFODNN7EXAMPLE") for pattern in rule.patterns)
    assert not any(pattern.search("not_an_access_key") for pattern in rule.patterns)
