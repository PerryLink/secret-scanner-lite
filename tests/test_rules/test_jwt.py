from secret_scanner.rules.jwt import JWTTokenRule


def test_jwt_rule_matches_token() -> None:
    rule = JWTTokenRule()
    token = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTYifQ.signature"
    assert any(pattern.search(token) for pattern in rule.patterns)
