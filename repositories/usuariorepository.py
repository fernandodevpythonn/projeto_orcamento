

class UsuarioRepository:
  def __init__(self,banco):
    self.db = banco

  def criar(self,nome,email,senha,perfil="usuario"):
    self.db.executar(
      """
      INSERT INTO usuarios
      (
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
      """,(nome,email,senha,perfil)
    )
    return self.db.cursor.lastrowid