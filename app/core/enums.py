from __future__ import annotations

import enum


class ColNum(enum.Enum):
    STEP = 0
    TYPE = enum.auto()
    MODE = enum.auto()
    MODE_VALUE = enum.auto()
    END_TYPE = enum.auto()
    OP = enum.auto()
    OP_VALUE = enum.auto()
    GOTO = enum.auto()
    REPORT_TYPE = enum.auto()
    REPORT_VALUE = enum.auto()
    STEP_NOTE = enum.auto()
