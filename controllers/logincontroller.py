from controllers.base_controller import BaseController
from flask import request,render_template

from repositories.usuariorepository import UsuarioRepository
from services.usuarioservice import UsuarioService
from database.connection import BancoMysql

class LoginController(BaseController):
  def __init__(self, app):
    self.rotas = [
      ('/registrar','registrar',self.registrar,['POST']),
      ('/paginalogin','paginalogin',self.paginalogin),
      ('/paginacadastro','paginacadastro',self.paginacadastro),
    ]

    super().__init__(app)
    self.db = BancoMysql()
    self.usuariorepository = UsuarioRepository(self.db)
    self.usuarioservice = UsuarioService(self.usuariorepository)
    
  def paginalogin(self):
    return render_template("/login/paginalogin.html")

  def paginacadastro(self):
    return render_template("/login/paginacadastro.html")

  def registrar(self):
    nome = request.form.get("nome")
    email = request.form.get("email")
    senha = request.form.get("senha")

    self.usuarioservice.cadastrar(
      nome = nome,
      email = email,
      senha = senha,
      perfil = "usuario"
    )

    sucesso = "cadastro realizado"

    return render_template("/login/paginalogin.html")