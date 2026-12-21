from flask import Flask
from dotenv import load_dotenv
import os
load_dotenv()
from database.connection import BancoMysql
from database.tables import TableBank
app = Flask(__name__)

db = BancoMysql()
tables = TableBank(db)
tables.executar()

if __name__ == "__main__":
  app.run(debug = os.getenv("DEBUG"))