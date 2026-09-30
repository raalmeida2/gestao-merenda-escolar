"""Conexão única com o banco de dados (SQLite). TODOS os módulos usam esta função.
Não altere este arquivo sem avisar o professor."""
import sqlite3
from pathlib import Path

CAMINHO_BANCO = Path(__file__).parent / "merenda.db"   # fica em database/merenda.db


def conectar():
    conn = sqlite3.connect(CAMINHO_BANCO)
    conn.row_factory = sqlite3.Row          # permite acessar por nome: linha["nome"]
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
