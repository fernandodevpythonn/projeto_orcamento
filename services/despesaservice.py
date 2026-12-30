

class DespesaService:
    def __init__(self,repository):
        self.repository = repository

    def adicionar_despesa(self,despesa,valor,tipo,data_pagamento):
        return self.repository.criar(
            despesa = despesa,
            valor = valor,
            tipo = tipo,
            data_pagamento = data_pagamento
        )
