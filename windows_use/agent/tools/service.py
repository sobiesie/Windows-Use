from typing import Literal

from windows_use.agent.desktop.service import Desktop as _Desktop
from windows_use.agent.tools.views import (
    App,
    Click,
    Desktop,
    Move,
    MultiEdit,
    MultiSelect,
    Scrape,
    Scroll,
    Shell,
    Shortcut,
    Type,
    Wait,
)
from windows_use.tools import Tool
from windows_use.vdm.core import create_desktop as vdm_create
from windows_use.vdm.core import remove_desktop as vdm_remove
from windows_use.vdm.core import rename_desktop as vdm_rename
from windows_use.vdm.core import switch_desktop as vdm_switch


@Tool("app_tool", model=App)
async def app_tool(
    mode: Literal["launch", "resize", "switch"] = "launch",
    name: str | None = None,
    loc: list[int] | None = None,
    size: list[int] | None = None,
    **kwargs,
) -> str:
    """Launch, switch, resize, or reposition Windows application windows."""
    desktop: _Desktop = kwargs["desktop"]
    return desktop.app(mode, name, loc, size)


@Tool("shell_tool", model=Shell)
async def shell_tool(command: str, timeout: int = 10, **kwargs) -> str:
    """Run a PowerShell command in the user's home directory."""
    desktop: _Desktop = kwargs["desktop"]
    response, status = desktop.execute_command(command, timeout=timeout)
    return f"Response: {response}\nStatus Code: {status}"


@Tool("click_tool", model=Click)
async def click_tool(
    loc: list[int],
    button: Literal["left", "right", "middle"] = "left",
    clicks: int = 1,
    **kwargs,
) -> str:
    """Click or hover at the specified screen coordinates."""
    x, y = loc
    desktop: _Desktop = kwargs["desktop"]
    desktop.click(loc, button, clicks)
    num_clicks = {0: "Hover", 1: "Single", 2: "Double", 3: "Triple"}
    return f"{num_clicks.get(clicks, str(clicks))} {button} click at ({x},{y})."


@Tool("type_tool", model=Type)
async def type_tool(
    loc: list[int],
    text: str = "",
    clear: Literal["true", "false"] = "false",
    caret_position: Literal["start", "idle", "end"] = "idle",
    press_enter: Literal["true", "false"] = "false",
    **kwargs,
):
    """Focus a text field at the specified coordinates and type text into it."""
    x, y = loc
    desktop: _Desktop = kwargs["desktop"]
    desktop.type(
        loc=loc, text=text, caret_position=caret_position, clear=clear, press_enter=press_enter
    )
    return f"Typed {text} at ({x},{y})."


@Tool("scroll_tool", model=Scroll)
async def scroll_tool(
    loc: list[int] | None = None,
    type: Literal["horizontal", "vertical"] = "vertical",
    direction: Literal["up", "down", "left", "right"] = "down",
    wheel_times: int = 1,
    **kwargs,
) -> str:
    """Scroll content at the specified location or current cursor position."""
    desktop: _Desktop = kwargs["desktop"]
    response = desktop.scroll(loc, type, direction, wheel_times)
    if response:
        return response
    return f"Scrolled {type} {direction} by {wheel_times} wheel times."


@Tool("move_tool", model=Move)
async def move_tool(loc: list[int], drag: bool = False, **kwargs) -> str:
    """Move the mouse cursor, or drag from its current position to the target."""
    x, y = loc
    desktop: _Desktop = kwargs["desktop"]
    if drag:
        desktop.drag(loc)
        return f"Dragged to ({x},{y})."
    desktop.move(loc)
    return f"Moved the mouse pointer to ({x},{y})."


@Tool("shortcut_tool", model=Shortcut)
async def shortcut_tool(shortcut: str, **kwargs) -> str:
    """Press a keyboard shortcut such as ctrl+c, alt+tab, or win."""
    desktop: _Desktop = kwargs["desktop"]
    desktop.shortcut(shortcut)
    return f"Pressed {shortcut}."


@Tool("multi_select_tool", model=MultiSelect)
async def multi_select_tool(
    press_ctrl: Literal["true", "false"] = "true", elements: list[list[int]] = [], **kwargs
) -> str:
    """Click multiple screen coordinates in sequence."""
    desktop: _Desktop = kwargs["desktop"]
    desktop.multi_select(press_ctrl, elements)
    elements_str = "\n".join([f"({x},{y})" for x, y in elements])
    return f"Multi-selected elements at {elements_str}."


@Tool("multi_edit_tool", model=MultiEdit)
async def multi_edit_tool(elements: list[list], **kwargs) -> str:
    """Type text into multiple input fields in one operation."""
    desktop: _Desktop = kwargs["desktop"]
    desktop.multi_edit(elements)
    elements_str = ",".join([f"({x},{y}) text={text}" for x, y, text in elements])
    return f"Multi-edited elements at {elements_str}."


@Tool("wait_tool", model=Wait)
async def wait_tool(duration: int, **kwargs) -> str:
    """Pause before the next automation action."""
    import asyncio

    await asyncio.sleep(duration)
    return f"Waited for {duration} seconds."


@Tool("scrape_tool", model=Scrape)
async def scrape_tool(url: str, **kwargs) -> str:
    """Extract visible browser content from the accessibility tree."""
    desktop: _Desktop = kwargs["desktop"]
    desktop_state = desktop.desktop_state
    tree_state = desktop_state.tree_state
    if not tree_state.dom_node:
        content = desktop.scrape(url)
        return f"URL:{url}\nContent:\n{content}"
    dom_node = tree_state.dom_node
    vertical_scroll_percent = dom_node.metadata.get("vertical_scroll_percent", 0)
    content = "\n".join([node.text for node in tree_state.dom_informative_nodes])
    header_status = (
        "[Reached top]"
        if vertical_scroll_percent <= 0
        else f"[Scroll up ({vertical_scroll_percent * 100:.2f}%) to see more content]"
    )
    footer_status = (
        "[Reached bottom]"
        if vertical_scroll_percent >= 100
        else f"[Scroll down ({(1 - vertical_scroll_percent) * 100:.2f}%) to see more content]"
    )
    return f"URL:{url}\nContent:\n{header_status}\n{content}\n{footer_status}"


@Tool("desktop_tool", model=Desktop)
async def desktop_tool(
    action: Literal["create", "remove", "rename", "switch"],
    desktop_name: str | None = None,
    new_name: str | None = None,
    **kwargs,
) -> str:
    """Create, remove, rename, or switch Windows virtual desktops."""
    try:
        match action:
            case "create":
                created_name = vdm_create(desktop_name)
                return f"Created desktop: '{created_name}'"
            case "remove":
                if not desktop_name:
                    return "Error: desktop_name is required for removal."
                vdm_remove(desktop_name)
                return f"Removed desktop '{desktop_name}'"
            case "rename":
                if not desktop_name or not new_name:
                    return "Error: desktop_name and new_name are required for rename."
                vdm_rename(desktop_name, new_name)
                return f"Renamed desktop '{desktop_name}' to '{new_name}'"
            case "switch":
                if not desktop_name:
                    return "Error: desktop_name is required for switching."
                vdm_switch(desktop_name)
                return f"Switched to desktop '{desktop_name}'"
            case _:
                return f"Error: Unknown action: {action}"
    except Exception as e:
        return f"Error executing desktop action '{action}': {str(e)}"
