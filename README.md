# Windows-Use

Windows-Use is a lean Windows GUI automation package intended for child-process integrations such as a Unity host process.

It keeps only the Windows automation stack:

- Windows UI Automation (UIA3) wrappers
- Virtual Desktop Manager helpers
- Desktop/window discovery and screenshots
- Accessibility tree capture
- Mouse, keyboard, app, scroll, scrape, shell, and virtual desktop tools

Removed from this branch:

- LLM agent loop and prompts
- Model providers
- Speech input/output
- Telemetry
- Interactive CLI setup
- Generated UIA reference docs

## Install

```bash
pip install windows-use
```

Or with `uv`:

```bash
uv add windows-use
```

## Basic Usage

```python
from windows_use import Desktop

desktop = Desktop(use_accessibility=True)
state = desktop.get_state()

desktop.click([100, 200])
desktop.type(loc=[100, 200], text="hello")
desktop.shortcut("ctrl+s")
```

## Tool Usage

```python
from windows_use import Desktop
from windows_use.agent.tools.service import click_tool, type_tool

desktop = Desktop()

click_tool.invoke(loc=[100, 200], desktop=desktop)
type_tool.invoke(loc=[100, 200], text="hello", desktop=desktop)
```

## Development

```bash
pytest
ruff check windows_use tests
```
