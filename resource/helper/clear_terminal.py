import os

def clear_terminal():
    os.system('cls' if os.name == 'nt' else 'clear')
    
    print("\033[H\033[2J\033[3J", end="")