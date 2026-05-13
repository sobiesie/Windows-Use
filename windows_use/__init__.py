"""Windows automation primitives for child-process integrations."""

from importlib import import_module

_LAZY_EXPORTS = {
    "Browser": ("windows_use.agent.desktop.views", "Browser"),
    "BUILTIN_TOOLS": ("windows_use.agent.tools", "BUILTIN_TOOLS"),
    "Desktop": ("windows_use.agent.desktop.service", "Desktop"),
    "DesktopState": ("windows_use.agent.desktop.views", "DesktopState"),
    "Size": ("windows_use.agent.desktop.views", "Size"),
    "Status": ("windows_use.agent.desktop.views", "Status"),
    "Tool": ("windows_use.tools", "Tool"),
    "Tree": ("windows_use.agent.tree.service", "Tree"),
    "Window": ("windows_use.agent.desktop.views", "Window"),
}

__all__ = list(_LAZY_EXPORTS)


def __getattr__(name: str):
    if name not in _LAZY_EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module_name, export_name = _LAZY_EXPORTS[name]
    value = getattr(import_module(module_name), export_name)
    globals()[name] = value
    return value
