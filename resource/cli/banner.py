import textwrap
import shutil

def banner():
  print("""\n ██╗███╗   ██╗███████╗███████╗██████╗ ████████╗ ██████╗ 
 ██║████╗  ██║██╔════╝██╔════╝██╔══██╗╚══██╔══╝██╔═══██╗
 ██║██╔██╗ ██║███████╗█████╗  ██████╔╝   ██║   ██║   ██║
 ██║██║╚██╗██║╚════██║██╔══╝  ██╔══██╗   ██║   ██║   ██║
 ██║██║ ╚████║███████║███████╗██║  ██║   ██║   ╚██████╔╝
 ╚═╝╚═╝  ╚═══╝╚══════╝╚══════╝╚═╝  ╚═╝   ╚═╝    ╚═════╝""")
  
  info = {
    "Author": "Aang Solihin",
    "Description": "A simple tool for entering data into a database MySQL table, according to the contents of the table's columns.",
    "Version": "1.0"
  }
  
  terminal_width = shutil.get_terminal_size((80, 20)).columns
  
  label_width = max(len(label) for label in info.keys()) + 1
   
  for label, value  in info.items():      
    prefix = f" {label.ljust(label_width)}: "
    
    wrapped = textwrap.fill(value, width=terminal_width, initial_indent=prefix, subsequent_indent=" " * len(prefix))
    
    print(wrapped)