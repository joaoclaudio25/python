# main.py
from modulos.aluno import Aluno
from modulos.professor import Professor
from modulos.coordenador import Coordenador
from funcoes.EntradaUniversidade import EntradaUniversidade

# Instâncias
aluna1 = Aluno('Viviane', 'vivi', 'v123', 'Informática')
prof1 = Professor('Tatiana', 'tati', 't123', 'Doutorado')
coord1 = Coordenador('Marcos', 'mk', 'm123')

entrada = EntradaUniversidade()



# Exemplo de uso do metodo abstrato
print(aluna1.consulta_nome() + " Curso: " + aluna1.consulta_curso())
print(prof1.consulta_nome() + " Titulação: " + prof1.consulta_titulacao())
print(coord1.tipo_pessoa())  # "Coordenador"

# Polimorfismo: todos passam pelo mesmo método
entrada.permite_entrada(aluna1)
entrada.permite_entrada(prof1)
entrada.permite_entrada(coord1)

#Histórico
# Adicionando ocorrências
aluna1.gera_ocorrencia("Chegou atrasada na aula")
aluna1.gera_ocorrencia("Participou do projeto X")

# Consultando histórico
aluna1.consulta_historico()


