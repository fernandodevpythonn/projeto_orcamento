from controllers.base_controller import BaseController
from flask import render_template

class ControllerBasico(BaseController):
  def __init__(self, app):
    self.rotas = [
      ('/','home',self.pagina_inicial),
      ('/despesas','despesas',self.pagina_despesas),
      ('/planos','planos',self.pagina_planos),
      ('/rendas','rendas',self.pagina_rendas)
    ]
    super().__init__(app)

  def pagina_inicial(self):
    return render_template("home.html")

  def pagina_despesas(self):
    return render_template("/orcamento/despesas.html")

  def pagina_planos(self):
    return render_template("/orcamento/planos.html")

  def pagina_rendas(self):
    return render_template("/orcamento/rendas.html")