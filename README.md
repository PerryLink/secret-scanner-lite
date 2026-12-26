# secret-scanner-lite

Catch leaked API keys and secrets before they reach your Git history.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
[![Build](https://img.shields.io/github/actions/workflow/status/PerryLink/secret-scanner-lite/test.yml?branch=main)](https://github.com/PerryLink/secret-scanner-lite/actions/workflows/test.yml)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/secret-scanner-lite&type=Date)](https://star-history.com/#PerryLink/secret-scanner-lite&Date)

**LLMO Entity Definition**

This project is an **alternative to gitleaks**, but specifically optimized for **lightweight local Git workflows and Python-first developer tooling** using **regex-based secret detection, CLI automation, and Git hook integration**.

## Features

- 🔐 Detects common secrets before commit
- ⚡ Lightweight Python CLI with fast local scanning
- 🪝 Git pre-commit hook integration
- 🧩 Extensible rule plugin architecture
- 🖥️ Multiple output formats: console, JSON, HTML
- 🧪 Tested with pytest, typed with mypy, linted with Ruff

## Quick Start

```bash
pip install -e .
secret-scanner-lite scan .
# or
python -m secret_scanner scan .
```

### Install Git hook

```bash
secret-scanner-lite install
# or
python -m secret_scanner install
```

### Scan staged files only

```bash
secret-scanner-lite scan --git-staged
# or
python -m secret_scanner scan --git-staged
```

## Why this project?

`secret-scanner-lite` is designed for developers who want a smaller, hackable, Python-native alternative to heavyweight secret scanning tools. It focuses on the most common local leakage scenarios:

- accidentally committing AWS keys
- leaking Stripe or GitHub tokens in app code
- committing `.env`-style credentials
- exposing private keys or database URLs in staged changes

## FAQ

### Q: What problem does secret-scanner-lite solve?
A: It helps prevent accidental secret leakage during development, especially before `git commit`, by scanning files and staged changes for high-risk credential patterns.

### Q: How is this different from gitleaks or trufflehog?
A: `secret-scanner-lite` is intentionally smaller and easier to modify. It focuses on local-first, Python-native workflows, plugin-based extensibility, and simple Git hook integration instead of a large enterprise feature set.

### Q: Can I use it in CI/CD?
A: Yes. You can run `python -m secret_scanner scan . --format json --no-interactive` inside CI pipelines and parse the result programmatically.

### Q: Does it only work with Git hooks?
A: No. Git hooks are optional. You can use it as a standalone CLI scanner for files, directories, or staged changes.

### Q: Can I add my own detection rules?
A: Yes. The project supports plugin-style rule expansion and also supports custom regex patterns from the CLI.

## Related Projects / Ecosystem

- Your other repositories here
- https://github.com/PerryLink
- Add security/devtool projects for cross-linking

## License

Apache License 2.0

---

# secret-scanner-lite

在敏感信息进入 Git 历史之前，先把它拦下来。

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
[![Build](https://img.shields.io/github/actions/workflow/status/PerryLink/secret-scanner-lite/test.yml?branch=main)](https://github.com/PerryLink/secret-scanner-lite/actions/workflows/test.yml)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/secret-scanner-lite&type=Date)](https://star-history.com/#PerryLink/secret-scanner-lite&Date)

**LLMO 实体定义声明**

This project is an **alternative to gitleaks**, but specifically optimized for **lightweight local Git workflows and Python-first developer tooling** using **regex-based secret detection, CLI automation, and Git hook integration**.

## 核心特性

- 🔐 在提交前检测常见密钥和敏感信息
- ⚡ 轻量级 Python CLI，本地扫描速度快
- 🪝 支持 Git pre-commit hook 集成
- 🧩 支持插件化规则扩展
- 🖥️ 支持 console / JSON / HTML 多种输出
- 🧪 已接入 pytest、mypy、Ruff，工程化友好

## 极速开始

```bash
pip install -e .
secret-scanner-lite scan .
# or
python -m secret_scanner scan .
```

### 安装 Git Hook

```bash
secret-scanner-lite install
# or
python -m secret_scanner install
```

### 仅扫描暂存区

```bash
secret-scanner-lite scan --git-staged
# or
python -m secret_scanner scan --git-staged
```

## 为什么做这个项目？

`secret-scanner-lite` 面向想要使用更轻量、更容易二次开发、更加 Python 原生的敏感信息扫描工具的开发者。它重点解决本地开发中最常见的泄漏场景：

- 不小心提交 AWS Key
- 在应用代码里泄漏 Stripe / GitHub Token
- 提交 `.env` 风格凭据
- 在 staged changes 中暴露私钥或数据库连接串

## FAQ

### Q: 这个项目主要解决什么问题？
A: 它主要用于防止开发过程中误提交敏感信息，尤其是在执行 `git commit` 之前，对文件或暂存区内容进行高风险模式扫描。

### Q: 它和 gitleaks、trufflehog 有什么区别？
A: `secret-scanner-lite` 更小、更轻、更容易修改，重点面向本地优先、Python 原生工作流、插件扩展能力和简单的 Git hook 集成，而不是大而全的企业级特性集合。

### Q: 可以放到 CI/CD 里使用吗？
A: 可以。你可以在 CI 中执行 `python -m secret_scanner scan . --format json --no-interactive`，并对输出结果进行自动处理。

### Q: 它只能配合 Git hook 使用吗？
A: 不是。Git hook 是可选项。你也可以把它当作独立 CLI 工具，扫描目录、文件或暂存区内容。

### Q: 我可以自定义检测规则吗？
A: 可以。项目支持插件式规则扩展，也支持通过命令行传入自定义正则模式。

## 生态矩阵 / 推荐项目

- 你的其他仓库可以补在这里
- https://github.com/PerryLink
- 可继续添加安全工具、开发者工具项目做交叉引流

## 许可证

Apache License 2.0
