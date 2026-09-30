"""Popula o banco com dados de teste para todos os grupos trabalharem sem esperar uns aos outros.
Uso: py dados_exemplo.py"""
from database.database import conectar
import app

app.criar_todas_as_tabelas()
with conectar() as conn:
    conn.executemany("INSERT INTO turmas (nome, qtd_alunos) VALUES (?, ?)",
                     [("1º DS", 32), ("2º DS", 30), ("3º LOG", 28)])
    conn.executemany("INSERT INTO alimentos (nome, unidade, qtd_atual, qtd_minima) VALUES (?, ?, ?, ?)",
                     [("Arroz", "kg", 50, 20), ("Feijão", "kg", 8, 15), ("Frango", "kg", 30, 10)])
    conn.execute("INSERT INTO cardapios (data, periodo, refeicao) VALUES ('2026-10-01', 'tarde', 'Arroz, feijão e frango')")
    conn.execute("INSERT INTO distribuicoes (data, turma_id, cardapio_id, qtd_servida) VALUES ('2026-10-01', 1, 1, 30)")
print("Dados de exemplo inseridos.")
