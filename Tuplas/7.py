tupla = ('segunda',"terça",'quarta','quinta','sexta','sabado','domingo')
numero = int(input('Escolha o dia da semana: 1 segunda e 7 domingo: '))
for i, atual in enumerate(tupla):
    if i == numero - 1:
        print(atual)