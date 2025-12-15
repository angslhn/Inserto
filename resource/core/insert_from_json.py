import json
from typing import Any
from resource.core import describe_table
from .insert_table import insert_table

def insert_from_json(target_file: str, target_table: str):
  table = describe_table(table_name=target_table)
  
  table_columns = [str(field.get("Field")) for field in table]
  
  with open(file=target_file, mode="r") as json_raw:
    json_object: tuple[dict[str, Any]] = json.load(json_raw)
  
  json_columns = list(json_object[0].keys())
  
  if not json_columns == table_columns:
    return print("\n    [x] Fields of json and table are not the same!")
  
  all_data_values: list[Any] = []
  
  for row in json_object:
    data = [row.get(col, None) for col in json_columns]
    
    all_data_values.append(data)
  
  is_success = insert_table(mode="many", table=target_table, columns=json_columns, record=all_data_values)
  
  if is_success > 0:
    return print("\n    [✓] Data was successfully inserted into the table!")