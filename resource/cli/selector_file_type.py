def selector_file_type():
  print("\n  [-] Select File Type")
  print("   1. Excel")
  print("   2. JSON")
  
  try :
    option = int(input("\n  [=] Select Menu => "))
    
    if option == 1 or option == 2:
      return option
    else:  
      return print("\n  [x] File Type Selection Not Available!")
  except ValueError:
    return print("\n  [x] File type can be selected by numbers!")