from __future__ import annotations

from abc import ABC, abstractmethod
import math
import pandas as pd

from app.model import file as file_io
from app.model import procedure
from app.core.enums import ColNum


class StepTableInitializer(ABC):
    @abstractmethod
    def init(self, table) -> None:
        ...


class NewProcedureInitializer(StepTableInitializer):
    def init(self, table) -> None:
        table.new_step(0)
        table.new_step(2)
        table.new_cell(2, ColNum.TYPE.value, method_name=table.generate_combo_box)

        table.reset_step_index()

        init_rest = ["Rest", "Step_time", "=", 3, "2", "Step_time", 1]
        for col, item in enumerate(init_rest):
            if col < ColNum.TYPE.value:
                set_col = col + 1
            else:
                set_col = col + 3

            if set_col in (
                ColNum.TYPE.value,
                ColNum.END_TYPE.value,
                ColNum.OP.value,
                ColNum.REPORT_TYPE.value,
            ):
                table.new_cell(0, set_col, text=item, method_name=table.generate_combo_box)
                table._TableWidget__change_combo_box(
                    0, set_col, str(item), table.find_method_box(set_col)
                )
            else:
                table.new_cell(0, set_col, text=item, method_name=table.generate_value_cell)
                table._TableWidget__change_value(0, set_col, item)


class FileLoadInitializer(StepTableInitializer):
    def __init__(self, file_name: str) -> None:
        self.file_name = file_name

    def init(self, table) -> None:
        load_step_list, temp_eis = file_io.load_full_excel(self.file_name)

        if load_step_list:
            del load_step_list[0]
        if temp_eis:
            del temp_eis[0]

        # EIS 경로 매칭
        for eis_item in temp_eis:
            eis_path = table.search_eis_path(eis_item[0], load_step_list)
            eis_item.append(eis_path)
            table.eis_parameters.append(eis_item)

        load_step_package = []
        package_main_index = []

        for idx, row in enumerate(load_step_list):
            if row:
                del row[-1]
            if row and not pd.isna(row[0]):
                package_main_index.append(idx)

        if not package_main_index:
            package_main_index = [0]
        package_main_index.append(len(load_step_list))

        for i, start in enumerate(package_main_index[:-1]):
            end = package_main_index[i + 1]
            load_step_package.append(load_step_list[start:end])

        set_row = 0
        for pkg in load_step_package:
            table.load_step(pkg, set_row)
            set_row += (len(pkg) + 1)
