from typing import Any

def get_column(table: tuple[dict[str, Any], ...]):
  table_column: list[str] = []
  
  for column in table:
    field_value = column.get("Field")
    
    if isinstance(field_value, str):
      table_column.append(field_value)
    else:
      table_column.append("")
  
  return table_column