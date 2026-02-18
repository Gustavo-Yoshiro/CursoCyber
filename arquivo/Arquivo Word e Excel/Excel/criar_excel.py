from openpyxl import Workbook
wb = Workbook()
ws = wb.active
ws.title = "Vendas"
ws.append(['Produto', 'Quantidade', 'Preço'])
ws.append(['Caneta', 50, 1.50])
ws.append(['Caderno', 20, 4.50])
ws.append(['Caderno c/ fig', 10, 50])
ws.append(['Lápis', 100, 0.85])
ws.append(['Borracha', 30, 0.50])
ws.append(['Apontador', 15, 2.25])

wb.save('dados.xlsx')
