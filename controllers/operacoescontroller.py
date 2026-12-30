from controllers.base_controller import BaseController
from flask import render_template
class OperacoesController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/paginacadastrocontas','paginacadastrocontas',self.paginacadastrodespesas),
            ('/paginacadastroplanos','paginacadastroplanos',self.paginacadastroplanos),
            ('/paginacadastrorendas','paginacadastrorendas',self.paginacadastrorendas)
        ]
        super().__init__(app)

    def paginacadastrodespesas(self):
        return render_template("/operacoes/cadastrodespesas.html")

    def paginacadastroplanos(self):
        return render_template("/operacoes/cadastroplanos.html")

    def paginacadastrorendas(self):
        return render_template("/operacoes/cadastrorendas.html")