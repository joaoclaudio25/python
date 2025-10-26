# modulos/aluno.py
from .pessoa import Pessoa
from funcoes.historico import Historico

class Aluno(Pessoa):
    def __init__(self, nome, login, senha, curso):
        super().__init__(nome, login, senha)
        self.__curso = curso
        self.__historico = Historico()  # <- inicializando aqui

    def consulta_curso(self):
        return self.__curso

    def tipo_pessoa(self):
        return "Aluno"

    def gera_ocorrencia(self, ocorrencia):
        self.__historico.add_ocorrencia(ocorrencia)

    def consulta_historico(self):
        self.__historico.imprime()

