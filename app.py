from flask import Flask

app = Flask(__name__)


@app.route("/")
def inicio():
    return """
    <!DOCTYPE html>
    <html lang="pt-br">
    <head>
        <meta charset="UTF-8">
        <title>Gestão da Merenda Escolar</title>
    </head>

    <body>
        <h1>🍽️ Gestão da Merenda Escolar</h1>

        <p>Sistema em desenvolvimento.</p>

        <h2>Módulos</h2>

        <ul>
            <li>👤 Cadastro e Usuários</li>
            <li>📦 Estoque e Alimentos</li>
            <li>🍽️ Cardápio e Planejamento</li>
            <li>🍴 Distribuição e Atendimento</li>
            <li>📊 Relatórios e Painel</li>
        </ul>

    </body>
    </html>
    """


if __name__ == "__main__":
    app.run(debug=True)