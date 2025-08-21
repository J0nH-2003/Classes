from gerenciadores.lista_pessoas import ListaPessoas

def main():
    lista = ListaPessoas()

    # Criando objetos e adicionando na lista
    lista.adicionar_pessoa("João", 30)
    lista.adicionar_pessoa("Maria", 25)
    lista.adicionar_pessoa("Carlos", 40)

    print("Lista inicial:")
    print(lista.listar_pessoas())

    # Editando objeto da lista
    lista.editar_pessoa(1, novo_nome="Mariana", nova_idade=26)

    print("\nApós edição:")
    print(lista.listar_pessoas())

    # Excluindo objeto da lista
    lista.excluir_pessoa(0)

    print("\nApós exclusão:")
    print(lista.listar_pessoas())

if __name__ == "__main__":
    main()