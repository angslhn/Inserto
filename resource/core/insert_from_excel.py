import pandas
from pandas import DataFrame
from .describe_table import describe_table
from .insert_table import insert_table

def insert_from_excel(target_file: str, target_table: str):
  table = describe_table(table_name=target_table)
  
  table_columns= [str(field.get("Field")) for field in table]
  
  data_frame: DataFrame = pandas.read_excel(io=target_file) # type: ignore
  
  data_frame = data_frame.where(pandas.notnull(data_frame), None) # type: ignore
  
  excel_columns = data_frame.columns.tolist()
  
  if not excel_columns == table_columns:
    return print("\n    [x] Fields of excel and table are not the same!")
  
  excel_values = data_frame.values.tolist()
  
  if not excel_values:
    return print("\n    [x] The Excel file is empty, no data has been inserted!")
  
  is_success = insert_table(mode="many", table=target_table, columns=excel_columns, record=excel_values)
  
  if is_success > 0:
    return print("\n    [✓] Data was successfully inserted into the table!")