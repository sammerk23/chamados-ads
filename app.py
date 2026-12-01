from flask import Flask, request

app = Flask(__name__)

chamados = []
proximo_id = 1

@app.get("/")
def inicio():
    return {
        "mensagem":"API de chamados em funcionamento"
    }

"""rotas"""

@app.post("/chamados")
def create_chamado():
    global chamados
    global proximo_id

    chamado = request.get_json()
    chamado["id"] = proximo_id
    chamados.append(chamado)
    proximo_id += 1
    chamado["status"] = "aberto"

    return {
        "message":"Chamado criado",
        "chamado": chamado,
    }, 201


@app.get("/chamados")
def get_chamados():
    global chamados
    return chamados

@app.get("/chamados/<int:chamado_id>")
def get_chamado_by_id(chamado_id):
    for chamado in chamados:
        if chamado["id"] == chamado_id:
            return chamado, 200

    return {"message":"Chamado não encontrado"}, 404