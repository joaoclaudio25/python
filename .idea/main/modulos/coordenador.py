# modulos/coordenador.py
from .pessoa import Pessoa

class Coordenador(Pessoa):
    def __init__(self, nome, login, senha):
        super().__init__(nome, login, senha)

    def tipo_pessoa(self):
        return "Coordenador"

