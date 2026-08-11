import requests
from bs4 import BeautifulSoup
import os

def scraping_literatura_brasileira():
    url = 'https://pt.wikipedia.org/wiki/Prêmio_Jabuti_-_Romance_Literário'
    
    print(f"Iniciando a automação... Acessando a Wikipédia: {url}")
    
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    resposta = requests.get(url, headers=headers)

    if resposta.status_code == 200:
        soup = BeautifulSoup(resposta.text, 'html.parser')
        
        tabelas = soup.find_all('table', class_='wikitable')
        
        nome_arquivo = 'maiores_livros_brasileiros.txt'
        
        with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
            arquivo.write("=== VENCEDORES DO PRÊMIO JABUTI DE ROMANCE LITERÁRIO ===\n\n")
            
            # Garante que encontrou pelo menos uma tabela
            if tabelas:
                linhas = tabelas[0].find_all('tr')[1:] 
                
                for linha in linhas:
                    colunas = linha.find_all('td')
                    
                    if colunas:
                        textos = [coluna.text.strip() for coluna in colunas if coluna.text.strip() != '']
                        
                        if len(textos) >= 3:
                            ano = textos[0]
                            autor = textos[1]
                            obra = textos[2]
                            
                            linha_formatada = f"Ano: {ano}\nAutor(a): {autor}\nObra: {obra}\n{'-'*50}\n"
                            arquivo.write(linha_formatada)
                            
            print(f"Sucesso! Os maiores romances brasileiros foram salvos no arquivo: {os.path.abspath(nome_arquivo)}")
        
    else:
        print(f"Falha na conexão. Código: {resposta.status_code}")

if __name__ == '__main__':
    scraping_literatura_brasileira()