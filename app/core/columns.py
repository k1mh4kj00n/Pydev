from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Callable, Optional, List, Type

from app.core.enums import ColNum
from app.model import procedure


@dataclass
class ColumnSpec:
    """
    컬럼 인터페이스 정의
    - value_type: float, str, enum 등 값 타입
    - editor: "combo" | "text" 구분
    - get_value / set_value: Step 객체와 매핑
    - get_items: combo 박스 아이템 생성 함수(table, row, step -> list[str])
    """
    col: ColNum
    value_type: Optional[Type]
    editor: str  # "combo" or "text"
    get_value: Callable[[procedure.Step], Any]
    set_value: Callable[[procedure.Step, Any], None]
    get_items: Optional[Callable[[Any, int, procedure.Step], List[str]]] = None


def _enum_name(v: Any) -> str:
    return getattr(v, "name", str(v))


COLUMN_SPECS: dict[ColNum, ColumnSpec] = {
    # ---- value 컬럼 ----
    ColNum.MODE_VALUE: ColumnSpec(
        col=ColNum.MODE_VALUE,
        value_type=float,
        editor="text",
        get_value=lambda s: getattr(s, "mode_val", None),
        set_value=lambda s, v: setattr(s, "mode_val", v),
    ),
    ColNum.OP_VALUE: ColumnSpec(
        col=ColNum.OP_VALUE,
        value_type=float,
        editor="text",
        get_value=lambda s: getattr(s, "condition_val", None),
        set_value=lambda s, v: setattr(s, "condition_val", v),
    ),
    ColNum.REPORT_VALUE: ColumnSpec(
        col=ColNum.REPORT_VALUE,
        value_type=float,
        editor="text",
        get_value=lambda s: getattr(s, "report_val", None),
        set_value=lambda s, v: setattr(s, "report_val", v),
    ),
    ColNum.STEP_NOTE: ColumnSpec(
        col=ColNum.STEP_NOTE,
        value_type=str,
        editor="text",
        get_value=lambda s: getattr(s, "notetext", None),
        set_value=lambda s, v: setattr(s, "notetext", v),
    ),
    # ---- combo 컬럼 ----
    ColNum.MODE: ColumnSpec(
        col=ColNum.MODE,
        value_type=str,
        editor="combo",
        get_value=lambda s: getattr(s, "mode", None),
        set_value=lambda s, v: None,  # Step.mode는 change_mode에서 처리
        get_items=lambda table, row, s: [str(x) for x in s.get_modes()] if hasattr(s, "get_modes") else [],
    ),
    ColNum.END_TYPE: ColumnSpec(
        col=ColNum.END_TYPE,
        value_type=str,
        editor="combo",
        get_value=lambda s: getattr(s, "condition", None),
        set_value=lambda s, v: None,
        get_items=lambda table, row, s: [
            str(x) for x in s.get_conditions(table._get_type_condition(row))
        ] if hasattr(s, "get_conditions") else [],
    ),
    ColNum.OP: ColumnSpec(
        col=ColNum.OP,
        value_type=str,
        editor="combo",
        get_value=lambda s: getattr(s, "operator", None),
        set_value=lambda s, v: None,
        get_items=lambda table, row, s: [
            str(x) for x in s.get_operator(
                table.find_step_index(row) or 0,
                table._get_type_condition(row)
            )
        ] if hasattr(s, "get_operator") else [],
    ),
    ColNum.REPORT_TYPE: ColumnSpec(
        col=ColNum.REPORT_TYPE,
        value_type=str,
        editor="combo",
        get_value=lambda s: getattr(s, "report", None),
        set_value=lambda s, v: None,
        get_items=lambda table, row, s: [str(x) for x in s.get_reports()] if hasattr(s, "get_reports") else [],
    ),
}
