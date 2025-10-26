from modulos.pessoa import Pessoa
from modulos.coordenador import Coordenador

class EntradaUniversidade:

    def __init__(self):
        pass

    def permite_entrada(self, pessoa):
        print("Pode entrar, " + pessoa.consulta_nome())

