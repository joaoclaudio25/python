# modulos/pessoa.py
from abc import ABC, abstractmethod

class Pessoa(ABC):
    def __init__(self, nome, login, senha):
        self.__nome = nome
        self.__login = login
        self.__senha = senha

    def consulta_nome(self):
        return self.__nome

    @abstractmethod
    def tipo_pessoa(self):
        """Método abstrato que deve ser implementado pelas subclasses."""
        pass
