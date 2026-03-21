# Secret Scanner Lite 实施计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** 构建一个轻量级的敏感信息扫描工具，通过插件化架构支持规则扩展，集成 Git hooks 实现提交前自动检测。

**Architecture:** 三层架构（CLI 层、核心服务层、插件系统层），使用 Python entry points 实现插件发现机制，Typer 构建 CLI，Rich 提供美观输出。

**Tech Stack:** Python 3.9+, Typer, Rich, pytest, ruff, mypy

---

## Milestone 1: 核心框架搭建

### Task 1.1: 初始化项目结构

**Files:**
- Create: `pyproject.toml`
- Create: `src/secret_scanner_lite/__init__.py`
- Create: `src/secret_scanner_lite/__main__.py`
- Create: `.gitignore`
- Create: `ruff.toml`

**Step 1: 创建 pyproject.toml**

```toml
[project]
name = "secret-scanner-lite"
version = "0.1.0"
description = "轻量级敏感信息扫描工具，防止密钥泄漏"
requires-python = ">=3.9"
dependencies = [
    "typer>=0.9.0",
    "rich>=13.0.0",
]

[project.optional-dependencies]
dev = [
    "pytest>=7.0.0",
    "pytest-cov>=4.0.0",
    "ruff>=0.1.0",
    "mypy>=1.0.0",
]

[project.scripts]
secret-scanner-lite = "secret_scanner_lite.cli:app"

[build-system]
requires = ["setuptools>=68.0", "wheel"]
build-backend = "setuptools.build_meta"

[tool.ruff]
line-length = 100
target-version = "py39"

[tool.ruff.lint]
select = ["E", "F", "I", "N", "W", "UP"]
ignore = ["E501"]

[tool.mypy]
python_version = "3.9"
strict = true
warn_return_any = true
warn_unused_configs = true

[tool.pytest.ini_options]
testpaths = ["tests"]
python_files = ["test_*.py"]
addopts = "--cov=secret_scanner_lite --cov-report=term-missing"
```

**Step 2: 创建包初始化文件**

```python
# src/secret_scanner_lite/__init__.py
"""Secret Scanner Lite - 轻量级敏感信息扫描工具"""

__version__ = "0.1.0"
```

**Step 3: 创建入口点**

```python
# src/secret_scanner_lite/__main__.py
"""允许通过 python -m secret_scanner_lite 运行"""

from secret_scanner_lite.cli import app

if __name__ == "__main__":
    app()
```

**Step 4: 创建 .gitignore**

```
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg
.pytest_cache/
.coverage
htmlcov/
.mypy_cache/
.ruff_cache/
venv/
.venv/
```

**Step 5: 创建 ruff.toml**

```toml
line-length = 100
target-version = "py39"

[lint]
select = ["E", "F", "I", "N", "W", "UP"]
ignore = ["E501"]
```

**Step 6: 安装依赖**

Run: `pip install -e ".[dev]"`
Expected: 成功安装所有依赖

**Step 7: 提交**

```bash
git add pyproject.toml src/ .gitignore ruff.toml
git commit -m "chore: initialize project structure"
```

---

### Task 1.2: 定义数据模型

**Files:**
- Create: `src/secret_scanner_lite/core/__init__.py`
- Create: `src/secret_scanner_lite/core/models.py`
- Create: `tests/test_models.py`

**Step 1: 写失败的测试**

```python
# tests/test_models.py
from pathlib import Path
from secret_scanner_lite.core.models import Match, ScanResult


def test_match_creation():
    match = Match(
        file_path=Path("test.py"),
        line_number=10,
        line_content="api_key = 'secret'",
        matched_text="secret",
        rule_name="Generic API Key",
        start_pos=10,
        end_pos=16,
    )
    assert match.file_path == Path("test.py")
    assert match.line_number == 10
    assert match.rule_name == "Generic API Key"


def test_scan_result_has_secrets():
    match = Match(
        file_path=Path("test.py"),
        line_number=10,
        line_content="api_key = 'secret'",
        matched_text="secret",
        rule_name="Test",
        start_pos=10,
        end_pos=16,
    )
    result = ScanResult(
        total_files=5,
        scanned_files=5,
        matches=[match],
        scan_time=0.5,
    )
    assert result.has_secrets is True
    assert len(result.matches) == 1


def test_scan_result_no_secrets():
    result = ScanResult(
        total_files=5,
        scanned_files=5,
        matches=[],
        scan_time=0.5,
    )
    assert result.has_secrets is False
```

**Step 2: 运行测试验证失败**

Run: `pytest tests/test_models.py -v`
Expected: FAIL with "ModuleNotFoundError: No module named 'secret_scanner_lite.core.models'"

**Step 3: 实现数据模型**

```python
# src/secret_scanner_lite/core/__init__.py
"""核心模块"""
```

```python
# src/secret_scanner_lite/core/models.py
"""数据模型定义"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Match:
    """单个匹配结果"""

    file_path: Path
    line_number: int
    line_content: str
    matched_text: str
    rule_name: str
    start_pos: int
    end_pos: int


@dataclass
class ScanResult:
    """扫描结果汇总"""

    total_files: int
    scanned_files: int
    matches: list[Match]
    scan_time: float

    @property
    def has_secrets(self) -> bool:
        """是否发现敏感信息"""
        return len(self.matches) > 0
```

**Step 4: 运行测试验证通过**

Run: `pytest tests/test_models.py -v`
Expected: PASS (3 tests)

**Step 5: 提交**

```bash
git add src/secret_scanner_lite/core/ tests/test_models.py
git commit -m "feat: add data models (Match, ScanResult)"
```

---

### Task 1.3: 定义插件基类

**Files:**
- Create: `src/secret_scanner_lite/plugins/__init__.py`
- Create: `src/secret_scanner_lite/plugins/base.py`
- Create: `tests/test_plugin_base.py`

**Step 1: 写失败的测试**

```python
# tests/test_plugin_base.py
import re
from secret_scanner_lite.plugins.base import RulePlugin, ReporterPlugin
from secret_scanner_lite.core.models import Match, ScanResult
from pathlib import Path


class TestRulePlugin(RulePlugin):
    @property
    def name(self) -> str:
        return "Test Rule"

    @property
    def description(self) -> str:
        return "A test rule"

    @property
    def patterns(self) -> list[re.Pattern]:
        return [re.compile(r"secret")]


def test_rule_plugin_interface():
    plugin = TestRulePlugin()
    assert plugin.name == "Test Rule"
    assert plugin.description == "A test rule"
    assert len(plugin.patterns) == 1
    assert plugin.patterns[0].pattern == "secret"


def test_rule_plugin_validate_match_default():
    plugin = TestRulePlugin()
    match = Match(
        file_path=Path("test.py"),
        line_number=1,
        line_content="secret",
        matched_text="secret",
        rule_name="Test",
        start_pos=0,
        end_pos=6,
    )
    assert plugin.validate_match(match) is True


class TestReporterPlugin(ReporterPlugin):
    def report(self, result: ScanResult) -> str:
        return f"Found {len(result.matches)} secrets"


def test_reporter_plugin_interface():
    plugin = TestReporterPlugin()
    result = ScanResult(total_files=1, scanned_files=1, matches=[], scan_time=0.1)
    output = plugin.report(result)
    assert output == "Found 0 secrets"


def test_reporter_plugin_interactive_confirm_default():
    plugin = TestReporterPlugin()
    assert plugin.interactive_confirm([]) is False
```

**Step 2: 运行测试验证失败**

Run: `pytest tests/test_plugin_base.py -v`
Expected: FAIL with "ModuleNotFoundError"

**Step 3: 实现插件基类**

```python
# src/secret_scanner_lite/plugins/__init__.py
"""插件系统"""
```

```python
# src/secret_scanner_lite/plugins/base.py
"""插件抽象基类"""

import re
from abc import ABC, abstractmethod
from secret_scanner_lite.core.models import Match, ScanResult


class RulePlugin(ABC):
    """规则插件基类"""

    @property
    @abstractmethod
    def name(self) -> str:
        """规则名称"""

    @property
    @abstractmethod
    def description(self) -> str:
        """规则描述"""

    @property
    @abstractmethod
    def patterns(self) -> list[re.Pattern]:
        """正则表达式模式列表"""

    def validate_match(self, match: Match) -> bool:
        """二次验证，减少误报（可选实现）"""
        return True


class ReporterPlugin(ABC):
    """输出插件基类"""

    @abstractmethod
    def report(self, result: ScanResult) -> str:
        """生成报告"""

    def interactive_confirm(self, matches: list[Match]) -> bool:
        """交互式确认（仅 Console Reporter 实现）"""
        return False
```

**Step 4: 运行测试验证通过**

Run: `pytest tests/test_plugin_base.py -v`
Expected: PASS (5 tests)

**Step 5: 提交**

```bash
git add src/secret_scanner_lite/plugins/ tests/test_plugin_base.py
git commit -m "feat: add plugin base classes (RulePlugin, ReporterPlugin)"
```

---

### Task 1.4: 创建基础 CLI 框架

**Files:**
- Create: `src/secret_scanner_lite/cli.py`
- Create: `tests/conftest.py`

**Step 1: 创建 pytest 配置**

```python
# tests/conftest.py
"""pytest 配置和 fixtures"""

import pytest
from pathlib import Path
from typer.testing import CliRunner


@pytest.fixture
def cli_runner():
    """CLI 测试运行器"""
    return CliRunner()


@pytest.fixture
def temp_dir(tmp_path):
    """临时目录 fixture"""
    return tmp_path
```

**Step 2: 实现基础 CLI**

```python
# src/secret_scanner_lite/cli.py
"""命令行接口"""

import typer
from rich.console import Console

app = typer.Typer(
    name="secret-scanner-lite",
    help="轻量级敏感信息扫描工具",
    add_completion=False,
)
console = Console()


@app.command()
def scan(
    path: str = typer.Argument(".", help="要扫描的路径"),
    format: str = typer.Option("console", help="输出格式 (console/json/html)"),
    git_staged: bool = typer.Option(False, help="仅扫描 Git 暂存区文件"),
    custom_pattern: list[str] = typer.Option(None, help="自定义正则模式"),
    no_interactive: bool = typer.Option(False, help="非交互模式"),
):
    """扫描文件中的敏感信息"""
    console.print("[yellow]扫描功能尚未实现[/yellow]")


@app.command()
def install(
    hook_type: str = typer.Option("pre-commit", help="Hook 类型"),
):
    """安装 Git hook"""
    console.print("[yellow]安装功能尚未实现[/yellow]")


@app.command()
def uninstall():
    """卸载 Git hook"""
    console.print("[yellow]卸载功能尚未实现[/yellow]")


@app.command(name="list-rules")
def list_rules():
    """列出所有可用规则"""
    console.print("[yellow]列表功能尚未实现[/yellow]")


if __name__ == "__main__":
    app()
```

**Step 3: 测试 CLI 可运行**

Run: `python -m secret_scanner_lite --help`
Expected: 显示帮助信息，包含 4 个命令

**Step 4: 提交**

```bash
git add src/secret_scanner_lite/cli.py tests/conftest.py
git commit -m "feat: add basic CLI framework with 4 commands"
```

---

## Milestone 2: 插件系统实现

### Task 2.1: 实现插件加载器

**Files:**
- Create: `src/secret_scanner_lite/plugins/loader.py`
- Create: `tests/test_loader.py`

**Step 1: 写失败的测试**

```python
# tests/test_loader.py
from secret_scanner_lite.plugins.loader import PluginLoader


def test_plugin_loader_initialization():
    loader = PluginLoader()
    assert loader is not None


def test_load_rule_plugins():
    loader = PluginLoader()
    rules = loader.load_rule_plugins()
    assert isinstance(rules, list)
    # 初始应该为空，因为还没注册插件
    assert len(rules) >= 0


def test_load_reporter_plugins():
    loader = PluginLoader()
    reporters = loader.load_reporter_plugins()
    assert isinstance(reporters, dict)
    # 初始应该为空
    assert len(reporters) >= 0
```

**Step 2: 运行测试验证失败**

Run: `pytest tests/test_loader.py -v`
Expected: FAIL with "ModuleNotFoundError"

**Step 3: 实现插件加载器**

```python
# src/secret_scanner_lite/plugins/loader.py
"""插件加载器"""

from importlib.metadata import entry_points
from secret_scanner_lite.plugins.base import RulePlugin, ReporterPlugin


class PluginLoader:
    """插件加载器，使用 entry points 机制"""

    def load_rule_plugins(self) -> list[RulePlugin]:
        """加载所有规则插件"""
        plugins = []
        eps = entry_points()

        # Python 3.10+ 使用 select()，3.9 使用字典访问
        if hasattr(eps, "select"):
            rule_eps = eps.select(group="secret_scanner.rules")
        else:
            rule_eps = eps.get("secret_scanner.rules", [])

        for ep in rule_eps:
            try:
                plugin_class = ep.load()
                plugins.append(plugin_class())
            except Exception as e:
                # 插件加载失败时跳过
                print(f"Warning: Failed to load plugin {ep.name}: {e}")

        return plugins

    def load_reporter_plugins(self) -> dict[str, ReporterPlugin]:
        """加载所有输出插件"""
        plugins = {}
        eps = entry_points()

        if hasattr(eps, "select"):
            reporter_eps = eps.select(group="secret_scanner.reporters")
        else:
            reporter_eps = eps.get("secret_scanner.reporters", [])

        for ep in reporter_eps:
            try:
                plugin_class = ep.load()
                plugins[ep.name] = plugin_class()
            except Exception as e:
                print(f"Warning: Failed to load reporter {ep.name}: {e}")

        return plugins
```

**Step 4: 运行测试验证通过**

Run: `pytest tests/test_loader.py -v`
Expected: PASS (3 tests)

**Step 5: 提交**

```bash
git add src/secret_scanner_lite/plugins/loader.py tests/test_loader.py
git commit -m "feat: add plugin loader using entry points"
```

---

### Task 2.2: 实现 AWS Keys 规则插件

**Files:**
- Create: `src/secret_scanner_lite/plugins/rules/__init__.py`
- Create: `src/secret_scanner_lite/plugins/rules/aws.py`
- Create: `tests/test_rules/__init__.py`
- Create: `tests/test_rules/test_aws.py`

**Step 1: 写失败的测试**

```python
# tests/test_rules/test_aws.py
import re
from pathlib import Path
from secret_scanner_lite.plugins.rules.aws import AWSKeysRule
from secret_scanner_lite.core.models import Match


def test_aws_rule_properties():
    rule = AWSKeysRule()
    assert rule.name == "AWS Keys"
    assert "AWS" in rule.description
    assert len(rule.patterns) >= 2  # Access Key 和 Secret Key


def test_aws_access_key_pattern():
    rule = AWSKeysRule()
    test_cases = [
        ("AKIAIOSFODNN7EXAMPLE", True),
        ("ASIATESTACCESSKEY123", True),
        ("not_an_access_key", False),
        ("AKIA", False),  # 太短
    ]

    for text, should_match in test_cases:
        matched = any(pattern.search(text) for pattern in rule.patterns)
        assert matched == should_match, f"Failed for: {text}"


def test_aws_secret_key_pattern():
    rule = AWSKeysRule()
    test_cases = [
        ("wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY", True),
        ("aws_secret_access_key = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCY'", True),
        ("short", False),
    ]

    for text, should_match in test_cases:
        matched = any(pattern.search(text) for pattern in rule.patterns)
        assert matched == should_match, f"Failed for: {text}"
```

**Step 2: 运行测试验证失败**

Run: `pytest tests/test_rules/test_aws.py -v`
Expected: FAIL with "ModuleNotFoundError"

**Step 3: 实现 AWS Keys 规则**

```python
# tests/test_rules/__init__.py
"""规则插件测试"""
```

```python
# src/secret_scanner_lite/plugins/rules/__init__.py
"""内置规则插件"""
```

```python
# src/secret_scanner_lite/plugins/rules/aws.py
"""AWS Keys 检测规则"""

import re
from secret_scanner_lite.plugins.base import RulePlugin


class AWSKeysRule(RulePlugin):
    """检测 AWS Access Key 和 Secret Key"""

    @property
    def name(self) -> str:
        return "AWS Keys"

    @property
    def description(self) -> str:
        return "检测 AWS Access Key ID 和 Secret Access Key"

    @property
    def patterns(self) -> list[re.Pattern]:
        return [
            # AWS Access Key ID: AKIA 或 ASIA 开头，20 个字符
            re.compile(r"(?:A3T[A-Z0-9]|AKIA|AGPA|AIDA|AROA|AIPA|ANPA|ANVA|ASIA)[A-Z0-9]{16}"),
            # AWS Secret Access Key: 40 个字符的 base64
            re.compile(r"(?i)aws(.{0,20})?(?:secret|access.?key)(.{0,20})?['\"]([a-z0-9/+=]{40})['\"]"),
            # 通用 AWS Secret 模式
            re.compile(r"(?i)(?:aws)?_?secret_?(?:access)?_?key['\"]?\s*[:=]\s*['\"]?([a-z0-9/+=]{40})['\"]?"),
        ]
```

**Step 4: 运行测试验证通过**

Run: `pytest tests/test_rules/test_aws.py -v`
Expected: PASS (3 tests)

**Step 5: 在 pyproject.toml 中注册插件**

修改 `pyproject.toml`，添加：

```toml
[project.entry-points."secret_scanner.rules"]
aws = "secret_scanner_lite.plugins.rules.aws:AWSKeysRule"
```

**Step 6: 提交**

```bash
git add src/secret_scanner_lite/plugins/rules/ tests/test_rules/ pyproject.toml
git commit -m "feat: add AWS Keys rule plugin"
```

---

### Task 2.3-2.6: 实现其他规则插件

按照 Task 2.2 的相同模式，依次实现：
- Task 2.3: GitHub Token 规则 (`github.py`)
- Task 2.4: Stripe Keys 规则 (`stripe.py`)
- Task 2.5: Database URL 规则 (`database.py`)
- Task 2.6: Private Key 规则 (`private_key.py`)

每个任务都遵循 TDD 流程：写测试 → 验证失败 → 实现 → 验证通过 → 注册插件 → 提交

---

## Milestone 3: 扫描引擎与输出

### Task 3.1: 实现文件工具

**Files:**
- Create: `src/secret_scanner_lite/utils/__init__.py`
- Create: `src/secret_scanner_lite/utils/file_utils.py`
- Create: `tests/test_file_utils.py`

核心功能：
- 递归遍历目录
- 过滤二进制文件
- 读取文件内容
- 获取 Git 暂存区文件列表

---

### Task 3.2: 实现扫描引擎

**Files:**
- Create: `src/secret_scanner_lite/core/scanner.py`
- Create: `tests/test_scanner.py`
- Create: `tests/fixtures/sample_with_secrets.py`
- Create: `tests/fixtures/sample_clean.py`

核心功能：
- 加载规则插件
- 扫描文件内容
- 应用正则匹配
- 二次验证
- 收集结果

---

### Task 3.3: 实现 Console Reporter

**Files:**
- Create: `src/secret_scanner_lite/plugins/reporters/__init__.py`
- Create: `src/secret_scanner_lite/plugins/reporters/console.py`
- Create: `tests/test_reporters/test_console.py`

核心功能：
- 使用 Rich 库美化输出
- 彩色显示匹配结果
- 交互式确认界面
- 进度条显示

---

### Task 3.4: 实现 JSON Reporter

**Files:**
- Create: `src/secret_scanner_lite/plugins/reporters/json.py`
- Create: `tests/test_reporters/test_json.py`

核心功能：
- 输出 JSON 格式结果
- 支持文件输出
- 机器可读格式

---

### Task 3.5: 实现 scan 命令

**Files:**
- Modify: `src/secret_scanner_lite/cli.py`
- Create: `tests/test_cli.py`

核心功能：
- 集成扫描引擎
- 支持路径参数
- 支持输出格式选择
- 支持自定义模式
- 错误处理

---

### Task 3.6: 实现 list-rules 命令

**Files:**
- Modify: `src/secret_scanner_lite/cli.py`

核心功能：
- 加载所有规则插件
- 显示规则列表
- 显示规则描述

---

## Milestone 4: Git Hook 集成

### Task 4.1: 实现 Git Hook Manager

**Files:**
- Create: `src/secret_scanner_lite/core/git_hooks.py`
- Create: `tests/test_git_hooks.py`

核心功能：
- 检测 Git 仓库
- 生成 pre-commit hook 脚本
- 安装 hook（处理已存在的情况）
- 卸载 hook
- 读取暂存区文件列表

---

### Task 4.2: 实现 install 命令

**Files:**
- Modify: `src/secret_scanner_lite/cli.py`

核心功能：
- 调用 GitHookManager.install_hook()
- 友好的成功/失败提示
- 错误处理

---

### Task 4.3: 实现 uninstall 命令

**Files:**
- Modify: `src/secret_scanner_lite/cli.py`

核心功能：
- 调用 GitHookManager.uninstall_hook()
- 确认提示
- 错误处理

---

### Task 4.4: 实现 --git-staged 参数

**Files:**
- Modify: `src/secret_scanner_lite/cli.py`
- Modify: `src/secret_scanner_lite/core/scanner.py`

核心功能：
- 仅扫描 Git 暂存区文件
- 集成到 scan 命令
- 测试 Git hook 工作流

---

## Milestone 5: 完善与发布

### Task 5.1: 实现 HTML Reporter

**Files:**
- Create: `src/secret_scanner_lite/plugins/reporters/html.py`
- Create: `tests/test_reporters/test_html.py`

核心功能：
- 生成 HTML 报告
- 可视化展示结果
- 支持文件输出

---

### Task 5.2: 补充规则插件

**Files:**
- Create: `src/secret_scanner_lite/plugins/rules/jwt.py`
- Create: `src/secret_scanner_lite/plugins/rules/generic.py`
- Create: `tests/test_rules/test_jwt.py`
- Create: `tests/test_rules/test_generic.py`

核心功能：
- JWT Token 检测
- 通用 API Key 检测

---

### Task 5.3: 编写 README

**Files:**
- Create: `README.md`
- Create: `LICENSE`

内容包括：
- 项目介绍
- 安装说明
- 使用示例
- GIF 演示
- 贡献指南

---

### Task 5.4: 配置 CI/CD

**Files:**
- Create: `.github/workflows/test.yml`
- Create: `.github/workflows/publish.yml`

核心功能：
- 自动运行测试
- 类型检查
- 代码质量检查
- 自动发布到 PyPI

---

### Task 5.5: 编写插件开发文档

**Files:**
- Create: `docs/plugin-development.md`

内容包括：
- 如何创建规则插件
- 如何创建输出插件
- 注册插件的方法
- 示例代码

---

### Task 5.6: 提升测试覆盖率

**Files:**
- 补充各模块的测试用例

目标：
- 覆盖率 >80%
- 覆盖边界情况
- 覆盖错误处理

---

### Task 5.7: 最终验收测试

**验收标准：**

1. 所有单元测试通过
```bash
pytest tests/ -v --cov=secret_scanner_lite --cov-report=term-missing
```

2. 类型检查通过
```bash
mypy src/
```

3. 代码质量检查通过
```bash
ruff check src/
```

4. 功能测试通过
```bash
# 基本扫描
secret-scanner-lite scan .

# 安装 Git hook
secret-scanner-lite install

# 测试 Git hook
echo "AKIAIOSFODNN7EXAMPLE" > test.py
git add test.py
git commit -m "test"  # 应该被拦截

# 卸载 Git hook
secret-scanner-lite uninstall

# 列出规则
secret-scanner-lite list-rules
```

5. 文档完整
- README.md 包含完整说明
- 包含 GIF 演示
- 插件开发文档完整

---

## 执行建议

**Plan complete and saved to `docs/plans/2026-03-08-secret-scanner-implementation.md`. Two execution options:**

**1. Subagent-Driven (this session)** - I dispatch fresh subagent per task, review between tasks, fast iteration

**2. Parallel Session (separate)** - Open new session with executing-plans, batch execution with checkpoints

**Which approach?**

