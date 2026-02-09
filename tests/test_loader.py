from secret_scanner.plugins.loader import PluginLoader


def test_plugin_loader_initialization() -> None:
    loader = PluginLoader()
    assert loader is not None


def test_load_rule_plugins() -> None:
    loader = PluginLoader()
    rules = loader.load_rule_plugins()
    assert isinstance(rules, list)


def test_load_output_plugins() -> None:
    loader = PluginLoader()
    outputs = loader.load_output_plugins()
    assert isinstance(outputs, dict)
