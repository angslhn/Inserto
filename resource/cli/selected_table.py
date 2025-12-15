from resource.core import search_table
from .selector_table import selector_table

def selected_table():
  tables = search_table()
      
  if len(tables) == 0:
    print("\n    [x] Tables are not available for selection!")
      
  selected = selector_table(tables=tables)
  
  return selected