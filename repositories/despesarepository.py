

class DespesaRepository:
    def __init__(self,banco):
        self.db = banco

    def criar(self,despesa,valor,tipo,data_pagamento):
        self.db.executar(
            """
            INSERT INTO despesas(
            despesa,
            valor,
            tipo,
            data_pagamento
            )
            VALUES
            (
            %s,
            %s,
            %s,
            %s
            )
            """,(despesa,valor,tipo,data_pagamento)
        )