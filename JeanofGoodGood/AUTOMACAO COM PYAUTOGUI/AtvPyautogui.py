import pyautogui
import pyperclip
import time
from datetime import datetime

# Configurações do robô
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.5

# Pega a data de hoje automaticamente (Ex: 31/03/2026)
data_atual = datetime.now().strftime('%d/%m/%Y')

# --- PASSO 1: Abrir o navegador e o site ---
pyautogui.press('win')
pyautogui.write('chrome') 
pyautogui.press('enter')
time.sleep(3)

site_bcb = "https://www.bcb.gov.br/estabilidadefinanceira/historicocotacoes"
pyautogui.write(site_bcb)
pyautogui.press('enter')

# Espera o site carregar 
time.sleep(8) 

# --- PASSO 2: Preencher o formulário e pesquisar ---
pyautogui.hotkey('ctrl', 'f')
pyautogui.write('Data Inicial')
pyautogui.press('esc')

pyautogui.press('tab')
pyautogui.write('01022026') 

pyautogui.press('tab')
data_atual_sem_barra = data_atual.replace('/', '')
pyautogui.write(data_atual_sem_barra)

pyautogui.press('tab')
pyautogui.write('dolar canadense') 

pyautogui.press('tab')
pyautogui.press('enter')

# Aguarda a tabela de resultados carregar na tela
time.sleep(6) 

# --- PASSO 3: O TRUQUE DE MESTRE (Cópia rápida) ---
pyperclip.copy('') # Limpa o copiar/colar

# Dá um clique no cantinho esquerdo da tela só para garantir o foco no navegador
pyautogui.click(x=10, y=500)
time.sleep(0.5)

# Seleciona tudo e copia 
pyautogui.hotkey('ctrl', 'a')
time.sleep(1) # Precisa de 1 segundo pro Chrome marcar tudo de azul
pyautogui.hotkey('ctrl', 'c')

# Imediatamente clica de novo no canto para TIRAR o azul da tela
pyautogui.click(x=10, y=500)
time.sleep(0.5)

texto_copiado = pyperclip.paste()

# --- PASSO 4: Leitura Blindada ---
# Transforma todo o texto numa lista sequencial de palavras, ignorando "paredes" da tabela
texto_limpo = texto_copiado.replace('\n', ' ').replace('\t', ' ')
palavras = texto_limpo.split()

valor_venda = ""

# Varre todas as palavras copiadas
for i in range(len(palavras)):
    # Se achou a data...
    if palavras[i] == data_atual:
        # Garante que existem palavras suficientes para frente
        if i + 3 < len(palavras):
            # Confirma se a próxima palavra é a letra 'A' (garantindo que é a linha da tabela e não o título)
            if palavras[i + 1] == "A":
                # A ordem correta na tabela é: [0]Data, [1]A, [2]Compra, [3]Venda
                valor_venda = palavras[i + 3]
                break

# Exibe o resultado final!
if valor_venda:
    mensagem = f"BINGO! Atividade Concluída!\n\nData: {data_atual}\nDólar Canadense (Venda): R$ {valor_venda}"
    pyautogui.alert(text=mensagem, title='Sucesso Absoluto')
else:
    pyautogui.alert(text="O robô copiou a página inteira, mas não conseguiu achar a sequência correta da tabela.", title="Erro")