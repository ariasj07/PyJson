import json
import os
import operator
from typing import Literal

op_map = {
    "==": operator.eq,   # igual
    "!=": operator.ne,   # distinto
    ">": operator.gt,    # mayor que
    "<": operator.lt,    # menor que
    ">=": operator.ge,   # mayor o igual que
    "<=": operator.le    # menor o igual que
}
class PyJson:
    def __init__(self, columns: list["str"], db_name: str):
        self.columns = {c: [{"last_generated": 0}] for c in columns}
        self.db_name = db_name
        self.__generate_column()
    def __generate_column(self):
        if os.path.exists(self.db_name):
            pass
        else:
            with open(self.db_name, "w", encoding="utf-8") as file:
                file.write("[")
                file.write(json.dumps(self.columns, indent=4, ensure_ascii=False))
                file.write("]")
    def insert_column(self, data: dict, column: str) -> None:
        with open(self.db_name, "r", encoding="utf-8") as file:
            info = json.loads(file.read())
            info = info[0]
            column_to_update = info[column]
            data["id"] = info[column][0]["last_generated"] + 1
            info[column][0]["last_generated"] = info[column][0]["last_generated"] + 1
            column_to_update.append(data)
            with open(self.db_name, "w", encoding="utf-8") as file:
                file.write("[")
                file.write(json.dumps(info, indent=4, ensure_ascii=False))
                file.write("]")
    def get_filtered_columns(self, where_column: str, where_subcolumn: str, condition_type: Literal["==", ">=", ">", "<=", "<"], value: any = None) -> list[dict] | None:
        operator_to_use = op_map[condition_type]
        with open(self.db_name, "r", encoding="utf-8") as file:
            info = json.loads(file.read())
        info = info[0]
        column_to_return: list[dict] = info[where_column][1:]  # Lista seleccionada sin contar el last generated
        to_return: list[dict] = []
        for i in column_to_return:
            if operator_to_use(i[where_subcolumn], value):
                to_return.append(i)
        return to_return if to_return else None

    def update_column(self, where_column: str, where_subcolumn: str, condition_type: Literal["==", ">=", ">", "<=", "<"], condition_value: any, subcolumn_to_update: str, new_value: any) -> None:
        operator_to_use = op_map[condition_type]
        with open(self.db_name, "r", encoding="utf-8") as file:
            info = json.loads(file.read())
        info = info[0]
        column_to_return: list[dict] = info[where_column][1:]
        a = [{**d, subcolumn_to_update: new_value} if operator_to_use(d[where_subcolumn], condition_value) else d for d in column_to_return]
        info[where_column] = a
        print(info)
        with open(self.db_name, "w", encoding="utf-8") as file:
            file.write(json.dumps(info, indent=4, ensure_ascii=False))
    @property
    def content(self):
        with open(self.db_name, "r", encoding="utf-8") as file:
            info = json.loads(file.read())
        return info

def delete():
    if os.path.exists("settin.json"):
        os.remove("settin.json")
    else:
        pass


if __name__ == "__main__":
    db = PyJson(columns=["name", "age"], db_name="settin.json")
