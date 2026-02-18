from docx import Document

doc = Document()

titulo = doc.add_heading(level=1)
execucao = titulo.add_run(' Texto Sublinhado e em Negrito'.strip())
execucao.bold = True
execucao.underline = True
doc.add_paragraph('Este é um parágrafo de exemplo.')
doc.add_paragraph('Este é outro parágrafo de exemplo.')
doc.save('documento.docx')
