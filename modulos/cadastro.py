"""GRUPO 1 - Cadastro e usuários.
Este arquivo já traz um EXEMPLO COMPLETO (turmas) para o grupo se inspirar.
Depois: usuários, perfis (admin, merendeira, gestor), login e permissões."""
from database.database import conectar


def criar_tabelas():
    with conectar() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS turmas (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                qtd_alunos INTEGER NOT NULL
            )""")
        conn.execute("""
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                usuario TEXT NOT NULL UNIQUE,
                senha TEXT NOT NULL,
                perfil TEXT NOT NULL      -- 'admin', 'merendeira' ou 'gestor'
            )""")


# ---------- FUNÇÕES QUE OS OUTROS GRUPOS PODEM USAR ----------
def listar_turmas():
    with conectar() as conn:
        return conn.execute("SELECT * FROM turmas ORDER BY nome").fetchall()


def buscar_turma(turma_id):
    with conectar() as conn:
        return conn.execute("SELECT * FROM turmas WHERE id = ?", (turma_id,)).fetchone()


def autenticar(usuario, senha):
    """Retorna o usuário (linha do banco) ou None. TODO: Grupo 1"""
    with conectar() as conn:
        return conn.execute(
            "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?", (usuario, senha)
        ).fetchone()


# ---------- FUNÇÕES INTERNAS DO MÓDULO ----------
def cadastrar_turma(nome, qtd_alunos):
    with conectar() as conn:
        conn.execute("INSERT INTO turmas (nome, qtd_alunos) VALUES (?, ?)", (nome, qtd_alunos))


def menu():
    while True:
        print("\n--- CADASTROS ---")
        print("1 - Cadastrar turma")
        print("2 - Listar turmas")
        print("0 - Voltar")
        opcao = input("Escolha: ").strip()
        if opcao == "1":
            nome = input("Nome da turma: ")
            qtd = int(input("Quantidade de alunos: "))
            cadastrar_turma(nome, qtd)
            print("Turma cadastrada!")
        elif opcao == "2":
            for t in listar_turmas():
                print(f'{t["id"]} - {t["nome"]} ({t["qtd_alunos"]} alunos)')
        elif opcao == "0":
            break
        else:
            print("Opção inválida.")
