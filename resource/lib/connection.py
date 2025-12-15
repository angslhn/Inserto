import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

host = os.getenv("DB_HOST", "")
port = int(os.getenv("DB_PORT", ""))
username = os.getenv("DB_USERNAME", "")
password = os.getenv("DB_PASSWORD", "")
database = os.getenv("DB_NAME", "")

connection = pymysql.connect(host=host,
                             port=port,
                             user=username,
                             password=password,
                             database=database,
                             cursorclass=pymysql.cursors.DictCursor)
