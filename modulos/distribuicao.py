"""GRUPO 4 - Distribuição e atendimento.
TODO: registrar distribuição, consultar histórico (por data e turma)."""
from database.database import conectar


def criar_tabelas():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS distribuicoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,               -- formato AAAA-MM-DD
                turma_id INTEGER NOT NULL REFERENCES turmas(id),
                cardapio_id INTEGER REFERENCES cardapios(id),
                qtd_servida INTEGER NOT NULL,
                usuario_id INTEGER REFERENCES usuarios(id),
                observacao TEXT
            )""")


# ---------- FUNÇÕES QUE OS OUTROS GRUPOS PODEM USAR ----------
def listar_historico():
    with conectar() as conn:
        return conn.execute("SELECT * FROM distribuicoes ORDER BY data DESC").fetchall()


def menu():
    print("\n[Distribuição] em construção - Grupo 4")
