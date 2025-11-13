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

        inserido = atual.inserir_local_ordenado(valor)
        if not inserido:
            novo = atual.split()

            if valor > atual.dados[atual.quantidade - 1]:
                novo.inserir_local_ordenado(valor)
            else:
                atual.inserir_local_ordenado(valor)

        self.__tamanho += 1
        return True
