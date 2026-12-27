from repositories.usuariorepository import UsuarioRepository


class UsuarioService:
  def __init__(self,repository):
    self.repository = repository

  def cadastrar(self,nome,email,senha,perfil="usuario"):
    return self.repository.criar(
      nome=nome,
      email=email,
      senha=senha,
      perfil=perfil
    )