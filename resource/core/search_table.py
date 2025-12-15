from resource.lib import connection, database

def search_table() -> list[str]:
  with connection.cursor() as cursor:
    sql = f"SHOW TABLES"
    
    cursor.execute(sql)
    
    result = cursor.fetchall()
    
    tables = [str(table) for item in result if (table := item.get(f"Tables_in_{database}")) is not None]
    
    return tables