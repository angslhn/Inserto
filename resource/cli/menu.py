import os
from resource.helper import clear_terminal
from pymysql.err import IntegrityError, DataError
from resource.core import describe_table, insert_from_excel, insert_from_json, insert_table
from .banner import banner
from .values_table import values_table
from .selector_file import selector_file
from .selected_table import selected_table
from .selector_file_type import selector_file_type

def menu(data_path: str):
  print("\n [Menu Program]")
  print("  1. Insert")
  print("  2. Insert From File")
  print("  3. Convert To Another")
  print("  4. Exit")

  try :
    option = int(input("\n [=] Select Menu => "))
    
    if option == 1:
      selected = selected_table()
      
      if selected is None:
        return
      
      table = describe_table(table_name=selected)
      
      insert = True
      is_first = True
      
      while insert:
        is_first = False
        
        columns, records = values_table(table_info=table)
        
        insert_table(mode="one", table=selected, columns=columns, record=records)

        insert = True if input("\n    [=] Add More Data (Y|N) => ").upper() == "Y" else False
      
        if not is_first and insert:
          clear_terminal()
          banner()
      
      return print("\n    [✓] Data was successfully inserted into the table")  
    elif option == 2:
      type = selector_file_type()
      
      if type is None:
        return
      
      table = selected_table()
      
      if table is None:
        return
      
      if type == 1:  
        selected = selector_file(folder_path=data_path, type="excel")
        
        if selected is None:
          return
        
        target_file = os.path.join(data_path, selected)
        
        insert_from_excel(target_file=target_file, target_table=table)
      elif type == 2:
        selected = selector_file(folder_path=data_path, type="json")
        
        if selected is None:
          return
        
        target_file = os.path.join(data_path, selected)
        
        insert_from_json(target_file=target_file, target_table=table)
    elif option == 3:
      return print("\n    [!] This feature is currently not available!")
    elif option == 4:
      return
    else:
      return print("\n [!] Menu not available!")
  except ValueError:
    print("\n [!] Menu can be selected by numbers!")
  except IntegrityError as e:
    code, _ = e.args 
   
    if code == 1062:
      print("\n    [!] The inserted data already exists!")
    else:
      print("\n    [!] A database constraint violation occurred!")
  except DataError as e:
    code, _ = e.args
      
    if code == 1406:
      print("\n    [!] One of the data inserted is too long!")
    else:
      print("\n    [!] One of the inserted data formats is incorrect!")
  except Exception as e:  
    print("\n    [!] An unexpected error occurred while inserting data!")