"""插件加载器。"""

from __future__ import annotations

from importlib.metadata import entry_points

from secret_scanner.outputs.console import ConsoleReporter
from secret_scanner.outputs.html import HTMLReporter
from secret_scanner.outputs.json import JSONReporter
from secret_scanner.plugins.base import ReporterPlugin, RulePlugin
from secret_scanner.rules.aws import AWSKeysRule
from secret_scanner.rules.database import DatabaseURLRule
from secret_scanner.rules.generic import GenericAPIKeyRule
from secret_scanner.rules.github import GitHubTokenRule
from secret_scanner.rules.jwt import JWTTokenRule
from secret_scanner.rules.private_key import PrivateKeyRule
from secret_scanner.rules.stripe import StripeKeysRule


class PluginLoader:
    """基于 entry points 的插件加载器。"""

    def load_rule_plugins(self) -> list[RulePlugin]:
        loaded: list[RulePlugin] = []
        eps = entry_points()
        if hasattr(eps, "select"):
            candidates = eps.select(group="secret_scanner.rules")
        else:
            candidates = eps.get("secret_scanner.rules", [])
        for ep in candidates:
            plugin_class = ep.load()
            loaded.append(plugin_class())
        if loaded:
            return loaded
        return [
            AWSKeysRule(),
            GitHubTokenRule(),
            StripeKeysRule(),
            DatabaseURLRule(),
            PrivateKeyRule(),
            JWTTokenRule(),
            GenericAPIKeyRule(),
        ]

    def load_output_plugins(self) -> dict[str, ReporterPlugin]:
        loaded: dict[str, ReporterPlugin] = {}
        eps = entry_points()
        if hasattr(eps, "select"):
            candidates = eps.select(group="secret_scanner.outputs")
        else:
            candidates = eps.get("secret_scanner.outputs", [])
        for ep in candidates:
            plugin_class = ep.load()
            loaded[ep.name] = plugin_class()
        if loaded:
            return loaded
        return {
            "console": ConsoleReporter(),
            "json": JSONReporter(),
            "html": HTMLReporter(),
        }
