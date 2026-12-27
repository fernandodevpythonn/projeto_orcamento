from controllers.base_controller import BaseController
from flask import render_template

class ControllerBasico(BaseController):
  def __init__(self, app):
    self.rotas = [
      ('/','home',self.pagina_inicial),
      ('/contas','contas',self.pagina_contas),
      ('/planos','planos',self.pagina_planos)
    ]
    super().__init__(app)

  def pagina_inicial(self):
    return render_template("home.html")

  def pagina_contas(self):
    return render_template("/orcamento/contas.html")

  def pagina_planos(self):
    return render_template("/orcamento/planos.html")