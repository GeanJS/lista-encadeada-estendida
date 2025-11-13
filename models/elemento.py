class Elemento:
    def __init__(self, capacidade = 8):
        self.__dados = [None] * capacidade
        self.__quantidade = 0
        self.__proximo = None
        self.__capacidade = capacidade

    @property
    def dados(self):
        return self.__dados

    @property
    def quantidade(self):
        return self.__quantidade

    @property
    def proximo(self):
        return self.__proximo

    @property
    def capacidade(self):
        return self.__capacidade

    def esta_cheio(self):
        return self.__quantidade >= self.__capacidade 

    def inserir_local_ordenado(self, valor):
        if self.esta_cheio():
            return False

        posicao = self.__quantidade
        i = 0
        while i < self.__quantidade:
            if self.__dados[i] is not None and valor <= self.__dados[i]:
                posicao = i
                break
            i+= 1

        j = self.__quantidade
        while j > posicao:
            self.__dados[j] = self.__dados[j - 1]
            j -= 1

        self.__dados[posicao] = valor
        self.__quantidade += 1
        
        return True

    def remover_local_por_indice(self, indice):
        if indice < 0 or indice >= self.__quantidade:
            return None

        valor_removido = self.__dados[indice]

        i = indice
        while i < self.__quantidade - 1:
            self.__dados[i] = self.__dados[i + 1]
            i += 1

        self.__dados[self.__quantidade - 1] = None

        self.__quantidade -= 1

        return valor_removido


    def split(self):
        novo = Elemento(self.__capacidade)
        meio = self.__quantidade // 2

        i, j = meio, 0
        while i < self.__quantidade:
            novo.__dados[j] = self.__dados[i]
            j += 1
            i += 1

        novo.__quantidade = j
        self.__quantidade = meio

        k = meio
        while k < self.__capacidade:
            self.__dados[k] = None
            k += 1


        novo.__proximo = self.__proximo
        self.__proximo = novo

        return novo

    def busca_local(self, valor):
        i = 0
        while i < self.__quantidade:
            if self.__dados[i] == valor:
                return i
            i += 1
        return None
