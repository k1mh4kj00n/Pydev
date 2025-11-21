from __future__ import annotations

from dataclasses import dataclass


@dataclass
class TableMemento:
    """TableWidget 모델 상태 스냅샷"""
    step_list: list
    box_list: list
    eis_parameters: list
