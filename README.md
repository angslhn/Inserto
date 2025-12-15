## Inserto

This program functions to enter data into the selected database table. The data source can come from manual input or external files such as Excel or JSON (without a nested structure). Users are required to create a table first to ensure the suitability of the data structure and prevent errors during processing.

### A few things are needed

- Terminal, Command Prompt or PowerShell to run the program

- Python version 3.8 or higher has been installed

### Documentation

Inserto has four menus, each of which has its own function, such as:

1. Insert - "This is a menu for adding data manually, several table options will appear in the database. *Make sure you have created a table according to the data you want to add"

2. Insert From File - "This is a menu that adds data automatically from an Excel or Json file (must not be nested), then several table options will appear in the database. *Make sure you've created a table that matches the data you want to add, and that the columns in the table and file match. Most importantly, the data type of the file column must match the data type of the database column."

3. Convert To Another - "This is a menu to retrieve all data from the selected table in the database which will later be converted to Excel or Json."

4. Exit - "Will exit the program."

This project structure provides a "data" folder and a ".env" file. You can insert files into the data folder, and you can enter the MySQL server credentials in the .env file. This is why I've uploaded the .env file to this repository so you can use it. The "resource" folder is the main logic behind this program.

*If you press CTRL + C, the program will automatically exit without even selecting option 4. Exit.

### How to run the program

#### 1. Clone repository

```bash
git clone https://github.com/angslhn/Inserto.git
```

#### 2. Move to project

```bash
cd Inserto
```

#### 3. Install the required packages

```bash
pip install -r requirements.txt
```

#### 4. Run program

```bash
python main.py
```

### Authors

- [@angslhn](https://www.github.com/angslhn)