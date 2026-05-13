"""Public exports for Windows-Use.

Imports are resolved lazily so lightweight modules can be used without
initializing the Windows automation stack.
"""

from importlib import import_module

_LAZY_EXPORTS = {
    "Agent": ("windows_use.agent", "Agent"),
    "Browser": ("windows_use.agent", "Browser"),
    "AgentEvent": ("windows_use.agent", "AgentEvent"),
    "EventType": ("windows_use.agent", "EventType"),
    "Event": ("windows_use.agent", "Event"),
    "BaseEventSubscriber": ("windows_use.agent", "BaseEventSubscriber"),
    "ConsoleEventSubscriber": ("windows_use.agent", "ConsoleEventSubscriber"),
    "FileEventSubscriber": ("windows_use.agent", "FileEventSubscriber"),
}

__all__ = list(_LAZY_EXPORTS)


def __getattr__(name: str):
    if name not in _LAZY_EXPORTS:
        raise AttributeError(f"module {__name__!r} has no attribute {name!r}")

    module_name, export_name = _LAZY_EXPORTS[name]
    value = getattr(import_module(module_name), export_name)
    globals()[name] = value
    return value
