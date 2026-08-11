from openpyxl import load_workbook
arquivo = load_workbook("C:\\Users\\samue\Downloads\\Automação com Python arquivos anexados 10 de março de 2026 2006\\Notas.xlsx")

aba_atual = arquivo.active
#print (arquivo.sheetnames)
aba_alunos = arquivo["aba1"]
#print(aba_atual)
print (aba_alunos["C3"].value)

print (aba_alunos.cell(row=3, column=3).value)

aba_alunos["F2"].value = "39"
aba_alunos["F3"].value = "40"
aba_alunos["F4"].value = "39"