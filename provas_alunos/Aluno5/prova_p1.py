"""
Prova P1 - Tópicos Essenciais para Programação (parte Python)

INSTRUÇÕES
- Responda apenas nos locais indicados (variável `resposta_1` e função `alunos_aprovados`).
- Não altere o enunciado nem a função `_testes`.
- Para conferir sua solução, execute o arquivo:  python prova_p1.py
- Ao terminar, salve como  prova_p1_SEUNOME.py  e envie o arquivo.
"""

NOME = "Victor Fernando Carvalho Praxedes"       # preencha com seu nome completo
MATRICULA = "2026211510468"  # preencha com sua matrícula


# ---------------------------------------------------------------------------
# QUESTÃO 1
#
# Explique, com suas palavras, a diferença entre uma LISTA e um DICIONÁRIO
# em Python. Dê um exemplo de situação em que usaria cada um e mostre um
# pequeno trecho de código criando e acessando um elemento de cada estrutura.
# ---------------------------------------------------------------------------

resposta_1 = """
Uma lista em Python é uma estrutura utilizada para armazenar vários elementos em uma sequência, sendo que cada elemento pode ser acessado por meio de sua posição (índice).

Já um dicionário é uma estrutura que armazena informações em pares de chave e valor, permitindo acessar cada informação por meio de sua chave. Por exemplo, utilizaria um dicionário para armazenar os dados de um aluno: aluno = {"nome": "Victor", "idade": 25}. Para acessar o nome, utilizaria aluno["nome"].
"""


# ---------------------------------------------------------------------------
# PROBLEMA 1
#
# Uma turma é representada por uma lista de dicionários. Cada dicionário
# tem o nome do aluno e a lista com as notas dele:
#
#   alunos = [
#       {"nome": "Carla", "notas": [7.0, 8.0, 9.0]},
#       {"nome": "Bruno", "notas": [5.0, 6.0]},
#   ]
#
# Implemente a função `alunos_aprovados`, que recebe essa lista e uma média
# mínima, e devolve uma lista com os NOMES dos alunos aprovados, em ordem
# alfabética.
#
# Regras:
#   - Um aluno é aprovado se a média aritmética das suas notas for maior
#     ou igual a `media_minima`.
#   - Um aluno sem nenhuma nota (lista vazia) é considerado reprovado.
#   - Se ninguém for aprovado, ou se a lista de alunos estiver vazia,
#     devolva uma lista vazia.
#   - A média mínima padrão é 6.0.
#
# Serão avaliados: a lógica, o tratamento dos casos especiais e a clareza
# do código.
# ---------------------------------------------------------------------------

def alunos_aprovados(alunos, media_minima=6.0):
    aprovados = []

    for aluno in alunos:
        notas = aluno["notas"]

        if len(notas) > 0:
            media = sum(notas) / len(notas)

            if media >= media_minima:
                aprovados.append(aluno["nome"])

    aprovados.sort()

    return aprovados


# ---------------------------------------------------------------------------
# TESTES (não altere esta parte)
# ---------------------------------------------------------------------------

def _testes():
    alunos = [
        {"nome": "Carla", "notas": [7.0, 8.0, 9.0]},  # média 8.0
        {"nome": "Bruno", "notas": [5.0, 6.0]},       # média 5.5
        {"nome": "Ana", "notas": [6.0, 6.0, 6.0]},    # média 6.0
        {"nome": "Davi", "notas": []},                # sem notas
    ]

    assert alunos_aprovados(alunos) == ["Ana", "Carla"], "Falhou: média mínima padrão"
    assert alunos_aprovados(alunos, media_minima=8.0) == ["Carla"], "Falhou: média mínima 8.0"
    assert alunos_aprovados(alunos, media_minima=9.5) == [], "Falhou: ninguém aprovado"
    assert alunos_aprovados([]) == [], "Falhou: lista de alunos vazia"
    print("Todos os testes passaram!")


if __name__ == "__main__":
    _testes()
