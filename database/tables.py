

class TableBank:
  def __init__(self,banco):
    self.banco = banco

  def executar(self):
    self.criar_usuarios()
    self.criar_tabela_despesas()
    self.criar_tabela_rendas()
    self.criar_tabela_planos()

    self.criar_adm()

  #tabelas
  def criar_usuarios(self):
    self.banco.executar("""
    CREATE TABLE IF NOT EXISTS usuarios(
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL,
    senha VARCHAR(255) NOT NULL,
    perfil VARCHAR(100) NOT NULL DEFAULT 'usuario'
    )
    """)

  def criar_tabela_despesas(self):
    self.banco.executar("""
    CREATE TABLE IF NOT EXISTS despesas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    despesa VARCHAR(255) NOT NULL,
    valor FLOAT NOT NULL,
    tipo VARCHAR(255) NOT NULL,
    data_pagamento DATE NOT NULL
    )
    """)

  def criar_tabela_rendas(self):
    self.banco.executar(
      """
      CREATE TABLE IF NOT EXISTS rendas (
      id INT AUTO_INCREMENT PRIMARY KEY,
      renda VARCHAR(255) NOT NULL,
      valor FLOAT NOT NULL,
      tipo VARCHAR(100) NOT NULL
      )
      """
    )

  def criar_tabela_planos(self):
    self.banco.executar(
      """
      CREATE TABLE IF NOT EXISTS planos(
      id INT AUTO_INCREMENT PRIMARY KEY,
      plano VARCHAR(255) NOT NULL,
      valor FLOAT NOT NULL,
      obs VARCHAR(255),
      data DATE
      )
      """
    )

  #administrador
  def criar_adm(self):
    resultado = self.banco.consultar_um(
      """
      SELECT id FROM usuarios WHERE perfil =%s
      """,("administrador",)
    )

    if not resultado:

      self.banco.executar(
        """
        INSERT INTO usuarios(
        nome,
        email,
        senha,
        perfil
        )
        VALUES
        (
        %s,
        %s,
        %s,
        %s
        )
        """,("fernando","fernandoadmin123@gmail.com","fernandoxx","administrador")
      )
