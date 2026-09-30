import sqlite3

CAMINHO_BANCO = "database/merenda.db"


def conectar():
    return sqlite3.connect(CAMINHO_BANCO)


def criar_banco():
    conexao = conectar()
    cursor = conexao.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS usuarios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            usuario TEXT UNIQUE NOT NULL,
            senha TEXT NOT NULL,
            perfil TEXT NOT NULL
        )
    """)

    cursor.execute("""
        INSERT OR IGNORE INTO usuarios
        (nome, usuario, senha, perfil)
        VALUES (?, ?, ?, ?)
    """, (
        "Administrador",
        "admin",
        "1234",
        "direcao"
    ))

    conexao.commit()
    conexao.close()