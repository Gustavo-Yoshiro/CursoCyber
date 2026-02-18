from openpyxl import load_workbook
from openpyxl import Workbook
wb = load_workbook('dados.xlsx')
ws = wb.active
vendas_mais_100 = []
for row in ws.iter_rows(min_row=2, values_only=True):
    if (row[1]*row[2]) > 100:
        vendas_mais_100.append(row)
wb_filtrado = Workbook()
ws_filtrado = wb_filtrado.active

ws_filtrado.append(['Produto', 'Quantidade', 'Preço'])

for venda in vendas_mais_100:
    ws_filtrado.append(venda)

wb_filtrado.save('vendas_filtradas.xlsx')

print('As vendas filtradas foram salvas em vendas_filtradas.xlsx')
