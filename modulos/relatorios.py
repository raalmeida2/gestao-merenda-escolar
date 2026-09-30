"""GRUPO 5 - Relatórios e painel.
Este módulo apenas LÊ dados dos outros (não cria tabelas próprias).
TODO: total servido por turma/dia, estoque baixo, painel resumido."""
from database.database import conectar


def criar_tabelas():
    pass  # este módulo não tem tabelas próprias


def total_servido_por_turma():
    """Exemplo de consulta que cruza módulos (distribuição + cadastro)."""
    with conectar() as conn:
        return conn.execute("""
            SELECT t.nome AS turma, SUM(d.qtd_servida) AS total
            FROM distribuicoes d
            JOIN turmas t ON t.id = d.turma_id
            GROUP BY t.nome
        """).fetchall()


def menu():
    print("\n[Relatórios] em construção - Grupo 5")
