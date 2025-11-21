from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Optional

from app.core.patterns.memento import TableMemento


class Command(ABC):
    """Undo/Redo 기본 커맨드"""

    def __init__(self, table) -> None:
        self.table = table
        self._before: Optional[TableMemento] = None
        self._after: Optional[TableMemento] = None

    def execute(self) -> None:
        self._before = self.table.create_memento()
        self._do()
        self._after = self.table.create_memento()

    def undo(self) -> None:
        if self._before:
            self.table.restore_memento(self._before)

    def redo(self) -> None:
        if self._after:
            self.table.restore_memento(self._after)

    @abstractmethod
    def _do(self) -> None:
        ...


class InsertStepCommand(Command):
    def __init__(self, table, row: int) -> None:
        super().__init__(table)
        self.row = row

    def _do(self) -> None:
        self.table.insert_step_above(self.row)


class DeleteStepBlockCommand(Command):
    def __init__(self, table, row: int) -> None:
        super().__init__(table)
        self.row = row

    def _do(self) -> None:
        self.table.delete_step_block(self.row)


class PasteStepCommand(Command):
    def __init__(self, table, row: int, col: int) -> None:
        super().__init__(table)
        self.row = row
        self.col = col

    def _do(self) -> None:
        self.table.paste_cells(self.row, self.col)
