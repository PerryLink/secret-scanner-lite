"""命令行接口。"""

from __future__ import annotations

import re
from pathlib import Path

import typer
from rich.console import Console

from secret_scanner.core.git_hooks import GitHookManager
from secret_scanner.core.scanner import ScannerEngine
from secret_scanner.outputs.console import ConsoleReporter
from secret_scanner.outputs.html import HTMLReporter
from secret_scanner.outputs.json import JSONReporter
from secret_scanner.plugins.loader import PluginLoader
from secret_scanner.utils.file_utils import get_git_staged_files

app = typer.Typer(name="secret-scanner", help="轻量级敏感信息扫描工具", add_completion=False)
console = Console()
_OUTPUT_FORMATS = {"console", "json", "html"}


@app.command()
def scan(
    path: str = typer.Argument(".", help="要扫描的路径"),
    format: str = typer.Option("console", help="输出格式: console/json/html"),
    git_staged: bool = typer.Option(False, "--git-staged", help="仅扫描 Git 暂存区文件"),
    custom_pattern: list[str] = typer.Option(None, "--custom-pattern", help="自定义正则模式"),
    no_interactive: bool = typer.Option(False, "--no-interactive", help="禁用交互确认"),
) -> None:
    """扫描文件中的敏感信息。"""
    output_format = format.lower()
    if output_format not in _OUTPUT_FORMATS:
        console.print(f"[red]不支持的输出格式:[/red] {format}")
        raise typer.Exit(code=2)

    if not git_staged and not Path(path).exists():
        console.print(f"[red]路径不存在:[/red] {path}")
        raise typer.Exit(code=2)

    engine = ScannerEngine()
    scan_paths = get_git_staged_files(Path.cwd()) if git_staged else [Path(path)]
    try:
        result = engine.scan_files(scan_paths, custom_patterns=custom_pattern)
    except re.error as exc:
        console.print(f"[red]自定义正则表达式无效:[/red] {exc}")
        raise typer.Exit(code=2) from exc

    if output_format == "json":
        typer.echo(JSONReporter().report(result))
    elif output_format == "html":
        typer.echo(HTMLReporter().report(result))
    else:
        ConsoleReporter().report(result)

    if result.has_secrets:
        if output_format == "console" and not no_interactive:
            if not ConsoleReporter().interactive_confirm(result.matches):
                raise typer.Exit(1)
            return
        raise typer.Exit(1)


@app.command()
def install(
    hook_type: str = typer.Option("pre-commit", "--hook-type", help="Hook 类型"),
) -> None:
    """安装 Git hook。"""
    try:
        GitHookManager(Path.cwd()).install_hook(hook_type)
    except (ValueError, OSError) as exc:
        console.print(f"[red]安装失败:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    console.print(f"[green]已安装 {hook_type} hook[/green]")


@app.command()
def uninstall() -> None:
    """卸载 Git hook。"""
    try:
        GitHookManager(Path.cwd()).uninstall_hook()
    except (ValueError, OSError) as exc:
        console.print(f"[red]卸载失败:[/red] {exc}")
        raise typer.Exit(code=1) from exc
    console.print("[green]已卸载 pre-commit hook[/green]")


@app.command(name="list-rules")
def list_rules() -> None:
    """列出所有可用规则。"""
    rules = PluginLoader().load_rule_plugins()
    for rule in rules:
        console.print(f"- {rule.name}: {rule.description}")


if __name__ == "__main__":
    app()
