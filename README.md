# chamados-ads

Kelvin Sammer Gonçalves Marques

# Objetivo do projeto
Criar uma API Rest usando Flask

# Como instalar
Para instalar as dependências, o comando "uv sync --locked" deve ser executado, garantindo assim a instalação de todas as dependências do projeto.

# Como executar
Para executar a aplicação, execute o comando "uv run flask --app app run --host=0.0.0.0 --port=5000" no Codespaces.

# Como acessar a rota e resposta esperada
Para acessar a rota, basta executar no terminal "curl -i http://localhost:5000/"
A resposta esperada será código HTTP 200 e o código Json "{
  "mensagem": "API de chamados em funcionamento"
}"
