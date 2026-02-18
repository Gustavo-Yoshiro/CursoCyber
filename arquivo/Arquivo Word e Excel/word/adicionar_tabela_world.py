from docx import Document

doc = Document()
table = doc.add_table(rows=5, cols=3, style='Table Grid')
for i in range(5):
    for j in range(3):
        table.cell(i, j).text = f'linha {i+1}, coluna {j+1}'
doc.save('tabela.docx')