from modelos.pessoa import Pessoa

class ListaPessoas:
    def __init__(self):
        self.pessoas = []

    def adicionar_pessoa(self, nome, idade):
        pessoa = Pessoa(nome, idade)
        self.pessoas.append(pessoa)

    def editar_pessoa(self, indice, novo_nome=None, nova_idade=None):
        if 0 <= indice < len(self.pessoas):
            if novo_nome:
                self.pessoas[indice].atualizar_nome(novo_nome)
            if nova_idade is not None:
                self.pessoas[indice].atualizar_idade(nova_idade)

    def excluir_pessoa(self, indice):
        if 0 <= indice < len(self.pessoas):
            del self.pessoas[indice]

    def listar_pessoas(self):
        return [str(p) for p in self.pessoas]