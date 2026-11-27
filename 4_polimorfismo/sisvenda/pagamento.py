from abc import ABC, abstractmethod


class Pagamento(ABC):
    """Classe abstrata base para as formas de pagamento de uma venda."""

    def __init__(self, valor = 0.0):
        self._valor = valor

    @abstractmethod
    def calcular_valor_final(self, valor: float):
        raise NotImplementedError("As classes filhas devem implementar calcular_valor_final().")


class PagamentoDebito(Pagamento):
    """Pagamento no débito, sem acréscimos ou descontos."""
    
    NOME = "Débito"

    def calcular_valor_final(self, valor: float):
        self._valor = valor
        return self._valor


class PagamentoPix(Pagamento):
    """Pagamento via PIX, com 5% de desconto."""

    NOME = "Pix"

    def calcular_valor_final(self, valor: float):
        self._valor = valor * 0.95
        return self._valor


class PagamentoDinheiro(Pagamento):
    """Pagamento em dinheiro, com 3% de desconto."""

    NOME = "Dinheiro"

    def calcular_valor_final(self, valor: float):
        self._valor = valor * 0.97
        return self._valor


class PagamentoCartao(Pagamento):
    """Pagamento no cartão de crédito, com 5% de acréscimo."""

    NOME = "Cartão de Crédito"

    def calcular_valor_final(self, valor: float):
        self._valor = valor * 1.05
        return self._valor