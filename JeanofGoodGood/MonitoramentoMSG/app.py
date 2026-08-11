from flask import Flask, request
import csv
from datetime import datetime

app = Flask(__name__)

# Essa é a rota que a Meta vai acessar
@app.route('/webhook', methods=['GET', 'POST'])
def webhook():
    # 1. VALIDAÇÃO: A Meta faz um teste (GET) para confirmar a conexão
    if request.method == 'GET':
        token_cadastrado = "senha_da_escala" 
        token_recebido = request.args.get('hub.verify_token')
        desafio = request.args.get('hub.challenge')
        
        if token_recebido == token_cadastrado:
            return desafio, 200
        return 'Falha na validação', 403

    # 2. RECEBIMENTO: Quando um aluno manda mensagem (POST)
    if request.method == 'POST':
        # Pega o horário exato do seu computador/servidor
        horario_chegada = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Abre o CSV e salva a linha
        with open('picos_atendimento.csv', mode='a', newline='', encoding='utf-8') as arquivo:
            escritor = csv.writer(arquivo)
            escritor.writerow([horario_chegada, "Mensagem Recebida"])
            
        print(f"✅ Nova mensagem registrada: {horario_chegada}")
        
        return 'OK', 200

if __name__ == '__main__':
    # Roda o servidor na porta 5000
    app.run(port=5000)