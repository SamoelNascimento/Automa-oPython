from openpyxl import load_workbook
# Carregar a planilha
workbook = load_workbook(r"C:\Users\samue\Documents\precos.xlsx")

planilha = arquivo.active

for linha in range (2, planilha.max_row + 1):
    preco_atual = planilha.cell(row=linha, column=2).value
    if preco_atual is not None:
        preco_novo = preco_atual * 1.10
        planilha.cell(row=linha, column=4).value = preco_novo