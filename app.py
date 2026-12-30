from flask import Flask
from dotenv import load_dotenv
import os
load_dotenv()
from database.connection import BancoMysql
from database.tables import TableBank

from controllers.controller_basico import ControllerBasico
from controllers.logincontroller import LoginController
from controllers.operacoescontroller import OperacoesController
from controllers.despesas_controller import DespesaController

app = Flask(__name__)

db = BancoMysql()
tables = TableBank(db)
tables.executar()

ControllerBasico(app)
LoginController(app)
OperacoesController(app)
DespesaController(app)

if __name__ == "__main__":
  app.run(debug = os.getenv("DEBUG"))