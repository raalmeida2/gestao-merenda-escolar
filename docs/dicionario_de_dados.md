# Dicionário de dados (CONTRATO DA TURMA)

> Preenchido em conjunto na Aula 1. Mudou algo aqui? Avise TODOS os grupos e o professor.

## Regras gerais
- Todo registro tem `id` numérico automático (chave primária).
- Datas sempre no formato texto `AAAA-MM-DD` (ex.: 2026-10-01).
- Períodos: `manha`, `tarde`, `noite`.
- Perfis de usuário: `admin`, `merendeira`, `gestor`.
- Unidades de medida: `kg`, `litro`, `unidade`.
- Banco: SQLite (`database/merenda.db`), sempre acessado por `database.database.conectar()`.

## Tabelas e donos
| Tabela | Dono | Quem consulta |
|---|---|---|
| turmas, usuarios | Grupo 1 | todos |
| alimentos, movimentacoes | Grupo 2 | Grupos 3, 5 |
| cardapios | Grupo 3 | Grupos 4, 5 |
| distribuicoes | Grupo 4 | Grupo 5 |

## O que cada grupo OFERECE aos outros (funções públicas)
- Grupo 1: `listar_turmas()`, `buscar_turma(id)`, `autenticar(usuario, senha)`
- Grupo 2: `listar_alimentos()`, `alimentos_abaixo_do_minimo()`
- Grupo 3: `buscar_cardapio(data, periodo)`
- Grupo 4: `listar_historico()`
- Grupo 5: só consulta (não oferece nada)

## Pedidos entre grupos (preencher)
| De | Para | O que precisa | Combinado? |
|---|---|---|---|
|   |   |   |   |
