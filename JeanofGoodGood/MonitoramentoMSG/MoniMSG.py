from flask import Flask, request
import csv
from datetime import datetime

app = Flask(__name__)

# Essa é a "porta" que o WhatsApp vai bater quando chegar mensagem
@app.route('/webhook', methods=['POST'])
def registrar_mensagem():
    # 1. Pega os dados que o WhatsApp enviou
    dados = request.json
    
    # 2. Registra o horário exato daquele momento
    horario_chegada = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 3. Salva no seu CSV (igual você fez no seu código!)
    with open('picos_atendimento.csv', mode='a', newline='') as arquivo:
        escritor = csv.writer(arquivo)
        # Aqui você pode salvar o horário e talvez o número ou ID da mensagem
        escritor.writerow([horario_chegada, "Mensagem Recebida"])
        
    print(f"Nova mensagem registrada às {horario_chegada}")
    
    # Responde pro WhatsApp que deu tudo certo
    return "OK", 200

if __name__ == '__main__':
    app.run(port=5000)