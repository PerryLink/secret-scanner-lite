import json

from secret_scanner.cli import app


def test_scan_json_output(cli_runner) -> None:
    result = cli_runner.invoke(
        app,
        ["scan", "tests/fixtures/sample_clean.py", "--format", "json", "--no-interactive"],
    )
    assert result.exit_code == 0
    assert '"has_secrets": false' in result.stdout


def test_list_rules(cli_runner) -> None:
    result = cli_runner.invoke(app, ["list-rules"])
    assert result.exit_code == 0
    assert "AWS Keys" in result.stdout


def test_scan_json_output_is_not_wrapped(cli_runner, tmp_path) -> None:
    secret_file = tmp_path / "long.py"
    secret_file.write_text(
        'secret_key = "' + "A" * 200 + '"\n', encoding="utf-8"
    )

    result = cli_runner.invoke(
        app,
        [
            "scan",
            str(secret_file),
            "--format",
            "json",
            "--no-interactive",
        ],
    )

    assert result.exit_code == 1
    data = json.loads(result.stdout)
    assert data["has_secrets"] is True


def test_scan_html_output(cli_runner) -> None:
    result = cli_runner.invoke(
        app,
        [
            "scan",
            "tests/fixtures/sample_clean.py",
            "--format",
            "html",
            "--no-interactive",
        ],
    )

    assert result.exit_code == 0
    assert result.stdout.startswith("<html>")
    assert "Secret Scanner Report" in result.stdout


def test_scan_rejects_unknown_format(cli_runner) -> None:
    result = cli_runner.invoke(
        app,
        [
            "scan",
            "tests/fixtures/sample_clean.py",
            "--format",
            "xml",
            "--no-interactive",
        ],
    )

    assert result.exit_code == 2
    assert "不支持的输出格式" in result.stdout


def test_scan_rejects_invalid_custom_pattern(cli_runner) -> None:
    result = cli_runner.invoke(
        app,
        [
            "scan",
            "tests/fixtures/sample_clean.py",
            "--custom-pattern",
            "[",
            "--no-interactive",
        ],
    )

    assert result.exit_code == 2
    assert "自定义正则表达式无效" in result.stdout


def test_scan_interactive_continue_allows_completion(cli_runner) -> None:
    result = cli_runner.invoke(
        app,
        ["scan", "tests/fixtures/sample_with_secrets.py"],
        input="y\n",
    )

    assert result.exit_code == 0


def test_scan_interactive_cancel_blocks(cli_runner) -> None:
    result = cli_runner.invoke(
        app,
        ["scan", "tests/fixtures/sample_with_secrets.py"],
        input="n\n",
    )

    assert result.exit_code == 1
