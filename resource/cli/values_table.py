import shutil
import textwrap
from typing import Any
from resource.helper import get_column

def values_table(table_info: tuple[dict[str, Any], ...]) -> tuple[list[str], list[str]]:
  print("\n [NOTE]")
    
  notes = ["Match the data type of the table column", "For column values that allow NULL, they will be automatically ignored"]
  
  terminal_width = shutil.get_terminal_size((80, 20)).columns
   
  for note in notes:      
    wrapped = textwrap.fill(note, width=terminal_width, initial_indent="  - ", subsequent_indent=" " * 4)
    
    print(wrapped)
  
  print("\n    [-] Data To Be Inserted:")
  
  final_field: list[str] = []
  final_record: list[str] = []
  
  for index, column in enumerate(get_column(table_info), start=0):
    field = table_info[index]['Field']
    
    is_nullable = table_info[index]['Null'] == 'YES'
    has_default = table_info[index]['Default'] is not None
    is_extra = len(table_info[index]['Extra']) > 0

    if is_nullable or has_default or is_extra:
      continue
      
    value = input(f"\n     - {column} => ")
    
    final_field.append(field)
    final_record.append(value)
    
  return final_field, final_record
  