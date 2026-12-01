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

# Endpoints
Get/chamados = Lista todos os chamados
Post/chamados = Cria um novo chamado
Get/chamados/id = Pega um chamado específico pelo ID

# Exemplo de cadastro
Um exemplo de cadastro é enviar via post o seguinte JSON:
```{
  "titulo": "Impressora sem conexão",
  "descricao": "A impressora do laboratório não aparece na rede.",
  "solicitante": "Ana",
  "prioridade": "media"
}```
O que deverá retornar algo como:
```{
        "descricao": "A impressora do laboratório não aparece na rede.",
        "id": 1,
        "prioridade": "media",
        "solicitante": "Ana",
        "status": "aberto",
        "titulo": "Impressora sem conexão"
    }```