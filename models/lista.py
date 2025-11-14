from models.elemento import Elemento

class Lista:
    def __init__(self, capacidade_por_elemento = 8):
        self.__inicio = None
        self.__tamanho = 0
        self.__capacidade_por_elemento = capacidade_por_elemento

    def esta_vazia(self):
        return self.__inicio is None

    def inserir_ordenado(self, valor):
        if self.__inicio is None:
            self.__inicio = Elemento(self.__capacidade_por_elemento)
            self.__inicio.inserir_local_ordenado(valor)
            self.__tamanho += 1
            return True

        atual = self.__inicio
        anterior = None

        while atual is not None and valor > atual.dados[atual.quantidade -1]:
            anterior = atual
            atual = atual.proximo

        if atual is None:
            atual = Elemento(self.__capacidade_por_elemento)
            anterior.Elemento__proximo = atual

        inserido = atual.inserir_local_ordenado(valor)

        if not inserido:
            novo = atual.split()

            if valor > atual.dados[atual.quantidade - 1]:
                novo.inserir_local_ordenado(valor)
            else:
                atual.inserir_local_ordenado(valor)

        self.__tamanho += 1
        return True

    def acessar_posicao(self, k):
        if k < 0 or k >= self.__tamanho:
            return None

        atual = self.__inicio
        contagem = 0

        while atual is not None:
            if k < contagem + atual.quantidade:
                indice_local = k - contagem
                return atual.dados[indice_local]

            contagem += atual.quantidade
            atual = atual.proximo

        return None

    def excluir_posicao(self, k):
        if k < 0 or k >= self.__tamanho:
            return None

        atual = self.__inicio
        anterior = None
        contagem = 0

        while atual is not None:
            if k < contagem + atual.quantidade:
                indice_local = k - contagem

                valor_removido = atual.remover_local_por_indice(indice_local)

                if atual.quantidade == 0:
                    if anterior is None:
                        self.__inicio = atual.proximo

                    else:
                        anterior._Elemento.__proximo = atual.proximo

                self.__tamanho -= 1
                return valor_removido

            contagem += atual.quantidade
            anterior = atual
            atual = atual.proximo

        return None


    def busca(self, valor):
        atual = self.__inicio
        
        while atual is not None:
            indice_local = atual.busca_local(valor)

            if indice_local is not None:
                return True

            atual = atual.proximo

        return False


    def posicao_de(self, valor):
        atual = self.__inicio
        contagem = 0

        while atual is not None:
            indice_local = atual.busca_local(valor)
            if indice_local is not None:
                return contagem + indice_local

            contagem += atual.quantidade
            atual = atual.proximo

        return None


    def listar_dados(self):
        atual = self.__inicio
        total = self.__tamanho
        resultado = [None] * total 
        posicao = 0

        while atual is not None:
            i = 0
            while i < atual.quantidade:
                resultado[posicao] = atual.dados[i]
                posicao += 1
                i += 1

            atual = atual.proximo

        return resultado


    def total(self):
        return self.__tamanho
