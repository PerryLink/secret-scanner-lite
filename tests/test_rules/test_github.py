from secret_scanner.rules.github import GitHubTokenRule


def test_github_rule_matches_pat() -> None:
    rule = GitHubTokenRule()
    assert any(
        pattern.search("ghp_1234567890abcdefghijklmnopqrstuvwxyzABCD")
        for pattern in rule.patterns
    )
    assert not any(pattern.search("github_token") for pattern in rule.patterns)
