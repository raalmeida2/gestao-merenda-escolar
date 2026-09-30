# Guia rápido de Git para o projeto (Windows / PowerShell)

## Logo no início da aula (uma vez por grupo)
```
git pull                                  # traz a estrutura nova que o professor publicou
git checkout -b grupo-2-estoque           # troque pelo nome da branch do seu grupo
```

## Rotina de todas as aulas
```
git pull origin main                      # traz novidades do professor
# ... programe ...
py app.py                                 # TESTE antes de enviar!
git add .
git commit -m "Estoque: cadastro de alimento funcionando"
git push -u origin grupo-2-estoque        # (-u só na primeira vez)
```
No fim da aula, avise o professor para revisar e integrar na `main`.

## Regras de ouro
1. Cada grupo mexe SOMENTE no seu arquivo em `modulos/`.
2. Quer mudar tabela ou função que outro grupo usa? Converse primeiro e atualize `docs/dicionario_de_dados.md`.
3. Nunca envie código que dá erro ao rodar `py app.py`.
4. Commits pequenos e frequentes, com mensagem que explique o que foi feito.
5. Dentro do grupo: um digita (piloto), outro revisa (copiloto) e trocam a cada 10-15 min.
6. Se o Git reclamar de conflito ou erro, PARE e chame o professor. Não apague pastas.
