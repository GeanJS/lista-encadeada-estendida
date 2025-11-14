from models.lista import Lista

def mostrar_nos(lista):
    atual = lista._Lista__inicio
    i = 1
    while atual is not None:
        print(f"Nó {i}: {atual.dados} (quantidade={atual.quantidade})")
        atual = atual.proximo
        i += 1
    print()


def teste_insercao_force_split():
    print("=== Teste 1: Forçando múltiplos splits ===")
    lista = Lista()

    # 8 elementos cabem em 1 nó. O 9º elemento gera split.
    # Inserindo 24 elementos causa 3 splits.
    for v in range(1, 25):
        lista.inserir_ordenado(v)

    print("Elementos inseridos de 1 a 24.")
    print("Lista:", lista.listar_dados())
    print("Nós gerados:")
    mostrar_nos(lista)
    return lista


def teste_insercao_reverse():
    print("=== Teste 2: Inserções em ordem decrescente ===")
    lista = Lista()
    for v in range(30, 0, -1):
        lista.inserir_ordenado(v)

    print("Lista:", lista.listar_dados())
    mostrar_nos(lista)
    return lista


def teste_insercao_dispersos():
    print("=== Teste 3: Inserções aleatórias específicas ===")
    lista = Lista()
    valores = [50, 10, 40, 30, 60, 5, 55, 1, 80, 20, 25, 27, 26, 24]
    for v in valores:
        lista.inserir_ordenado(v)

    print("Lista:", lista.listar_dados())
    mostrar_nos(lista)
    return lista


def teste_buscas(lista):
    print("=== Teste 4: Buscas ===")
    for v in [1, 10, 55, 500]:
        print(f"busca({v}) ->", lista.busca(v))
    print()


def teste_posicao_de(lista):
    print("=== Teste 5: posicao_de ===")
    for v in [1, 27, 80, -1]:
        print(f"posicao_de({v}) ->", lista.posicao_de(v))
    print()


def teste_acessar(lista):
    print("=== Teste 6: acessar_posicao ===")
    for k in [0, lista.total() // 2, lista.total() - 1]:
        print(f"acessar_posicao({k}) ->", lista.acessar_posicao(k))
    print()


def teste_exclusoes(lista):
    print("=== Teste 7: Exclusões completas ===")

    # Remover primeiro elemento
    print("Removendo o primeiro:")
    print(lista.excluir_posicao(0))
    print(lista.listar_dados())
    mostrar_nos(lista)

    # Remover último elemento
    print("Removendo o último:")
    print(lista.excluir_posicao(lista.total() - 1))
    print(lista.listar_dados())
    mostrar_nos(lista)

    # Remover elemento do meio
    meio = lista.total() // 2
    print(f"Removendo posição do meio ({meio}):")
    print(lista.excluir_posicao(meio))
    print(lista.listar_dados())
    mostrar_nos(lista)

    # Remover até sobrar poucos nós
    print("Removendo tudo para testar remoção de nós vazios:")
    while lista.total() > 0:
        lista.excluir_posicao(0)

    print("Lista final:", lista.listar_dados())
    mostrar_nos(lista)


def main():
    # 1. Teste que prova splits fortemente
    lista1 = teste_insercao_force_split()

    # 2. Teste que prova inserção reversa
    lista2 = teste_insercao_reverse()

    # 3. Teste com valores aleatórios (prova robustez)
    lista3 = teste_insercao_dispersos()

    # 4. Testar cada funcionalidade com a lista3
    teste_buscas(lista3)
    teste_posicao_de(lista3)
    teste_acessar(lista3)
    teste_exclusoes(lista3)


if __name__ == "__main__":
    main()

