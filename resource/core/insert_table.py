from typing import Any, Literal
from resource.lib import connection

def insert_table(mode: Literal["one", "many"], table: str, columns: list[str], record: list[Any]):
    with connection.cursor() as cursor:
      str_columns = ",".join(columns)
      
      placeholders = ",".join(["%s"] * len(columns))
      
      sql = f"INSERT INTO {table} ({str_columns}) VALUES ({placeholders})"
      
      if mode == "one":
        cursor.execute(sql, record)
      elif mode == "many":
        cursor.executemany(sql, record)
      
      connection.commit()
      
      return cursor.rowcount