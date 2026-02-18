from docx import Document
doc = Document('documento.docx')
palavras = []
for paragraph in doc.paragraphs:
    print(paragraph.text)
palavra_especial = input('Digite a palavra que voce quer mudar no texto: ')
palavra_troca = input('Digite a palavra pelo a qual queira mudar: ')
for paragraph in doc.paragraphs:
    texto_modificado = paragraph.text.replace(palavra_especial, palavra_troca)
    paragraph.text = texto_modificado

doc.save('documento.docx')

