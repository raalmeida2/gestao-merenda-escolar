"""GRUPO 2 - Estoque e alimentos.
TODO: cadastrar alimento, registrar entrada/saída, consultar quantidade, alerta de estoque baixo."""
from database.database import conectar


def criar_tabelas():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS alimentos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                unidade TEXT NOT NULL,            -- 'kg', 'litro', 'unidade'
                qtd_atual REAL NOT NULL DEFAULT 0,
                qtd_minima REAL NOT NULL DEFAULT 0
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS movimentacoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                alimento_id INTEGER NOT NULL REFERENCES alimentos(id),
                tipo TEXT NOT NULL,               -- 'ENTRADA' ou 'SAIDA'
                quantidade REAL NOT NULL,
                data TEXT NOT NULL,               -- formato AAAA-MM-DD
                usuario_id INTEGER REFERENCES usuarios(id)
            )""")


# ---------- FUNÇÕES QUE OS OUTROS GRUPOS PODEM USAR ----------
def listar_alimentos():
    with conectar() as conn:
        return conn.execute("SELECT * FROM alimentos ORDER BY nome").fetchall()


def alimentos_abaixo_do_minimo():
    with conectar() as conn:
        return conn.execute(
            "SELECT * FROM alimentos WHERE qtd_atual < qtd_minima"
        ).fetchall()


def menu():
    print("\n[Estoque] em construção - Grupo 2")
