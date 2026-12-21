

class TableBank:
  def __init__(self,banco):
    self.banco = banco

  def executar(self):
    self.criar_usuarios()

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