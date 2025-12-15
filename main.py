import os
from resource.lib import connection
from resource.cli import banner, menu
from resource.helper import clear_terminal

def main():
  clear_terminal()
  
  banner()
  
  try:
    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
    
    if not os.path.exists(data_path):
      os.makedirs(data_path)
    
    menu(data_path=data_path)
  except KeyboardInterrupt:
    print("\n\n [>] Forced termination of the program")
  finally:
    if connection.open:
      connection.close()
    
    print("\n [>] Exit from program...")
    
if __name__ == "__main__":
  main()