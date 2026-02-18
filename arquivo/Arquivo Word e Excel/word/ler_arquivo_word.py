from docx import Document

doc = Document('documento.docx')
for paragraph in doc.paragraphs:
    print(paragraph.text)
