def selector_table(tables: list[str]):
  print("\n   [-] All Available Tables in Database:")
  
  for no, table in enumerate(tables, start=1):
    print(f"    {no}. {table}")
  
  try:
    option = int(input("\n   [=] Select Table => "))
    
    if 1 <= option <= len(tables):
      return tables[option - 1]
    else:
      return print("\n   [x] The selected table is not available!")
  except ValueError: 
    return print("\n   [x] The entered table selection is invalid!")
  