"""终端输出。"""

from __future__ import annotations

from rich.console import Console
from rich.table import Table

from secret_scanner.core.models import Match, ScanResult
from secret_scanner.plugins.base import ReporterPlugin


class ConsoleReporter(ReporterPlugin):
    def __init__(self) -> None:
        self.console = Console()

    def report(self, result: ScanResult) -> str:
        if not result.matches:
            message = f"未发现敏感信息，已扫描 {result.scanned_files} 个文件。"
            self.console.print(f"[green]{message}[/green]")
            return message

        table = Table(title="疑似敏感信息")
        table.add_column("文件")
        table.add_column("行号")
        table.add_column("规则")
        table.add_column("内容")
        for match in result.matches:
            table.add_row(
                str(match.file_path),
                str(match.line_number),
                match.rule_name,
                match.matched_text,
            )
        self.console.print(table)
        return f"发现 {len(result.matches)} 处疑似敏感信息"

    def interactive_confirm(self, matches: list[Match]) -> bool:
        if not matches:
            return True
        answer = self.console.input(
            "[yellow]是否继续？输入 y 继续，其它键取消：[/yellow] "
        )
        return answer.strip().lower() == "y"
