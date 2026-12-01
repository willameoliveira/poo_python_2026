from datetime import datetime
from item_venda import Item_Venda
from produto import Produto
from pagamento import Pagamento

class Venda:

    _ultimo_id = 0

    def __init__(self, data_venda:datetime = datetime.now()):
        self._valor_total = 0.0
        self._data_venda = data_venda
        self._itens: list[Item_Venda] = []
        self._pagamento: Pagamento = None
        Venda._ultimo_id += 1
        self._id = Venda._ultimo_id
    
    @property
    def itens(self):
        return self._itens
    
    def adicionar_item(self, produto: Produto, quantidade: int):
        if produto.decrementar_estoque(quantidade):
            novo_item = Item_Venda(produto, quantidade)
            self._itens.append(novo_item)
            self._valor_total += novo_item.valor
            return True
        else:
            return False

    def remover_item(self, produto: Produto):
        for item in self._itens:
            if item.produto == produto:
                self._itens.remove(item)
                self._valor_total -= item.valor
                produto.incrementar_estoque(item.quantidade)
                return True
        return False

    def calcular_valor_total(self):
        # calculo total não é mais necessário aqui
        #self._valor_total = sum(item.valor for item in self._itens)
        return self._valor_total

    def finalizar_venda(self, pagamento: Pagamento):
        """Gera o comprovante da venda com base na forma de pagamento escolhida.
        O pagamento é calculado usando polimorfismo."""
        
        self._pagamento = pagamento

        string = "\n========== COMPROVANTE =========="
        string += f"\nVenda: {self._id}"
        string += f"\nData: {self._data_venda.strftime('%d/%m/%Y %H:%M:%S')}"
        string += "\n---------------------------------"

        for item in self._itens:
            string += str(item)
            
        string += "\n---------------------------------"
        string += f"\nValor total: R$ {self.calcular_valor_total():.2f}"
        string += f"\nForma de pagamento: {self._pagamento.NOME}"
        string += f"\nValor final: R$ {self._pagamento.calcular_valor_final(self._valor_total):.2f}"
        string += "\n================================="

        return string
