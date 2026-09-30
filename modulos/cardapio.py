"""GRUPO 3 - Cardápio e planejamento.
TODO: cadastrar refeição, relacionar a dia/período, consultar cardápio."""
from database.database import conectar


def criar_tabelas():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS cardapios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,               -- formato AAAA-MM-DD
                periodo TEXT NOT NULL,            -- 'manha', 'tarde' ou 'noite'
                refeicao TEXT NOT NULL,           -- ex.: 'Arroz, feijão e frango'
                observacao TEXT
            )""")


# ---------- FUNÇÕES QUE OS OUTROS GRUPOS PODEM USAR ----------
def buscar_cardapio(data, periodo):
    with conectar() as conn:
        return conn.execute(
            "SELECT * FROM cardapios WHERE data = ? AND periodo = ?", (data, periodo)
        ).fetchone()


def menu():
    print("\n[Cardápio] em construção - Grupo 3")
