import os
from typing import Literal

def selector_file(folder_path: str, type: Literal["excel", "json"]):
  extension = "xlsx" if type == "excel" else "json"
  
  files = [file for file in os.listdir(folder_path) if file.endswith(f".{extension}")]
  
  if len(files) == 0:
    return print(f"\n    [x] Could not find file of type {type}!")
  
  print(f"\n    [-] All Available {type.capitalize()} Files:")
  
  for no, file in enumerate(files, start=1):
    print(f"     {no}. {file}")
  
  try:
    option = int(input("\n    [=] Select File => "))
    
    if 1 <= option <= len(files):
      return files[option - 1]
    else:
      return print("\n    [x] The selected file is not available!")
  except ValueError: 
    return print("\n    [x] The entered file selection is invalid!")
  