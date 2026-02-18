from docx import Document
from openpyxl import load_workbook
wb = load_workbook('relatorio.xlsx')
ws = wb.active
linhas = ws.max_row
colunas = ws.max_column

doc = Document()
table = doc.add_table(rows=linhas, cols=colunas, style='Table Grid')
for i, row in enumerate(ws.iter_rows(values_only=True)):
    for j, cell in enumerate(row):
        table.cell(i, j).text = str(cell)
doc.save('tabela_e_w.docx')
