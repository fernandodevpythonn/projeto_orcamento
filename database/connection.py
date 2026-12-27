from dotenv import load_dotenv
import os
import mysql.connector
load_dotenv()
from mysql.connector import Error

class BancoMysql:
  def __init__(self):
    banco = os.getenv("DB_NAME")
    try:
      conexao = mysql.connector.connect(
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        host = os.getenv("DB_HOST"),
        port = int(os.getenv("DB_PORT"))
      )
      cursor = conexao.cursor()
      cursor.execute("""SELECT COUNT(*) FROM information_schema.SCHEMATA WHERE SCHEMA_NAME = %s""",(banco,))
      resultado = cursor.fetchone()[0]
      if resultado == 0:
        cursor.execute(f"CREATE DATABASE `{banco}`")
        print(f"banco {banco} criado com sucesso")
      cursor.close()
      conexao.close()
      self.conexao = mysql.connector.connect(
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        host = os.getenv("DB_HOST"),
        database = banco,
        port = int(os.getenv("DB_PORT"))
      )
      self.cursor = self.conexao.cursor()
    except Error as e:
      print(f"Erro ao conectar ao banco {e}")

  def executar(self,sql,parametros=None):
    self.cursor.execute(sql,parametros or ())
    self.conexao.commit()

  def consultar(self,sql,parametros=None):
    self.cursor.execute(sql,parametros or ())
    return self.cursor.fetchall()

  def consultar_um(self,sql,parametros=None):
    self.cursor.execute(sql,parametros or ())
    return self.cursor.fetchone()