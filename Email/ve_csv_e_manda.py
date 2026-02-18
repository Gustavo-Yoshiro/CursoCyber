import csv
import smtplib
from email.message import EmailMessage

servidor = smtplib.SMTP('smtp.gmail.com', 587)
servidor.starttls()
servidor.login('twsts761@gmail.com', 'riln iiio yhsp jtvx')

with open('destinatarios.csv', 'r') as arquivo:
    leitor = csv.reader(arquivo)
    next(leitor)
    for linha in leitor:
        msg = EmailMessage()
        msg['Subject'] = 'Relatório Semanal'
        msg['From'] = 'twsts761@gmail.com'
        msg['To'] = linha
        msg.set_content(f'Olá {linha}, do arquivo csv')
        servidor.send_message(msg)

servidor.quit()

