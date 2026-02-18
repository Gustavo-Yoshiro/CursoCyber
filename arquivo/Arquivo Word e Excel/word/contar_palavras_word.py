from docx import Document

doc = Document('documento.docx')
palavras = []
for paragraph in doc.paragraphs:
    paragraph.text.strip()
    palavras_separadas = paragraph.text.split(' ')
    palavras.extend(palavras_separadas)
#usei append e nao deu, pois o append ele adiciona a lista inteira e o extend ele concatona
print(f'A quantidade de palavras no arquivo é de {len(palavras)} palavras!')
