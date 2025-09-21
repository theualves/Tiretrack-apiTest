from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app) # Permite que seu React se conecte

# Nosso "banco de dados" em memória
veiculos = [
    { "id": 1, "placa": "ABC-1234", "marca": "Volvo", "modelo": "FH 540" }
]

# Endpoint para LISTAR todos os veículos
@app.route('/api/veiculos', methods=['GET'])
def get_veiculos():
    return jsonify(veiculos)

# Endpoint para CADASTRAR um novo veículo
@app.route('/api/veiculos', methods=['POST'])
def add_veiculo():
    novo_veiculo = request.json
    novo_veiculo['id'] = len(veiculos) + 1
    veiculos.append(novo_veiculo)

    print(f"--- VEÍCULO RECEBIDO: {novo_veiculo} ---")
    print(f"--- FROTA ATUAL: {veiculos} ---")

    return jsonify({"mensagem": "Veículo cadastrado com sucesso!", "veiculo": novo_veiculo}), 201

if __name__ == '__main__':
    app.run(debug=True, port=5000)