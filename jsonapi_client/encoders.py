from collections.abc import Callable
from datetime import datetime
from typing import Any

import jsonpickle

from .parser import Json

JsonValue = str | int | bool | float | Json | None


class JsonEncoder(jsonpickle.handlers.BaseHandler):
    def __init__(self, func: Callable[..., JsonValue]) -> None:
        self.func = func

    def flatten(  # type: ignore[override]
        self, obj: Any, data: dict[str, Any]
    ) -> JsonValue:
        return self.func(obj)


def register(type: type, func: Callable[..., JsonValue]) -> None:
    registry = jsonpickle.handlers.registry
    registry.register(type, JsonEncoder(func))  # type: ignore[arg-type]


def to_timestamp(obj: datetime) -> float:
    return obj.timestamp()


register(datetime, to_timestamp)
