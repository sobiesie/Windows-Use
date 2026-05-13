from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class SharedBaseModel(BaseModel):
    model_config = ConfigDict(extra="allow")

    thought: str = Field(default="", description="Optional caller-side context.")


class App(SharedBaseModel):
    mode: Literal["launch", "resize", "switch"] = Field(default="launch")
    name: str | None = None
    loc: list[int] | None = None
    size: list[int] | None = None


class Click(SharedBaseModel):
    loc: list[int]
    button: Literal["left", "right", "middle"] = "left"
    clicks: Literal[0, 1, 2] = 1


class Shell(SharedBaseModel):
    command: str
    timeout: int | None = 10


class Type(SharedBaseModel):
    loc: list[int]
    text: str
    clear: bool = False
    caret_position: Literal["start", "idle", "end"] = "idle"
    press_enter: bool = False


class MultiSelect(SharedBaseModel):
    press_ctrl: bool = False
    elements: list[list[int]]


class MultiEdit(SharedBaseModel):
    elements: list[list]


class Scroll(SharedBaseModel):
    loc: list[int] | None = None
    type: Literal["horizontal", "vertical"] = "vertical"
    direction: Literal["up", "down", "left", "right"] = "down"
    wheel_times: int = 1


class Move(SharedBaseModel):
    loc: list[int]
    drag: bool = False


class Shortcut(SharedBaseModel):
    shortcut: str


class Wait(SharedBaseModel):
    duration: int


class Scrape(SharedBaseModel):
    url: str


class Desktop(SharedBaseModel):
    action: Literal["create", "remove", "rename", "switch"]
    desktop_name: str | None = None
    new_name: str | None = None
