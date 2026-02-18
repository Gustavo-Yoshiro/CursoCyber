def converter_data(data):
    meses = [
        "Janeiro", "Fevereiro", "Março", "Abril", "Maio", "Junho", 
        "Julho", "Agosto", "Setembro", "Outubro", "Novembro", "Dezembro"
    ]
    dia, mes, ano = data.split('/')
    mes_nome = meses[int(mes) - 1] #janeiro é 0
    return f"{dia} de {mes_nome} de {ano}"




data = input('Digite a data no formato DD/MM/AAAA: ')
print(converter_data(data))
