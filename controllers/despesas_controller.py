from flask import request,url_for,redirect
from controllers.base_controller import BaseController
from database.connection import BancoMysql
from repositories.despesarepository import DespesaRepository
from services.despesaservice import DespesaService

class DespesaController(BaseController):
    def __init__(self, app):
        self.rotas = [
            ('/cadastrardespesa','cadastrardespesa',self.cadastrardespesa,['POST'])
        ]
        super().__init__(app)

        self.db = BancoMysql()
        self.despesasrepository = DespesaRepository(self.db)
        self.despesaservice = DespesaService(self.despesasrepository)

    def cadastrardespesa(self):
        despesa = request.form.get("despesa")
        valor = request.form.get("valor")
        tipo = request.form.get("tipo")
        data_pagamento = request.form.get("data")

        self.despesaservice.adicionar_despesa(despesa,valor,tipo,data_pagamento)

        return redirect(
            url_for("despesas")
        )