# 插件开发指南

## 规则插件
继承 `secret_scanner.plugins.base.RulePlugin` 并实现：
- `name`
- `description`
- `patterns`
- 可选 `validate_match`

## 输出插件
继承 `secret_scanner.plugins.base.ReporterPlugin` 并实现：
- `report(result)`
- 可选 `interactive_confirm(matches)`

## 通过 entry points 注册
在 `pyproject.toml` 中添加：
```toml
[project.entry-points."secret_scanner.rules"]
my_rule = "my_package.rules:MyRule"
```
