from resource.lib import connection

def describe_table(table_name: str):
  with connection.cursor() as cursor:
    sql = f"SHOW COLUMNS FROM {table_name}"
    
    cursor.execute(sql)
    
    result = cursor.fetchall()
    
    return result