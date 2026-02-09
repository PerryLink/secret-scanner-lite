from secret_scanner.rules.database import DatabaseURLRule


def test_database_rule_matches_connection_url() -> None:
    rule = DatabaseURLRule()
    assert any(
        pattern.search("postgres://user:pass@localhost:5432/db")
        for pattern in rule.patterns
    )
    assert not any(pattern.search("postgres://localhost/db") for pattern in rule.patterns)
