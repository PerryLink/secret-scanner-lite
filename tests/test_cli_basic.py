from secret_scanner.cli import app


def test_cli_help(cli_runner) -> None:
    result = cli_runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "scan" in result.stdout
    assert "install" in result.stdout
    assert "uninstall" in result.stdout
    assert "list-rules" in result.stdout
