lista_destinatarios = ['twsts761@gmail.com', 'gutasaito@gmail.com']
from email.message import EmailMessage
import smtplib

# Inicializa o servidor SMTP
servidor = smtplib.SMTP('smtp.gmail.com', 587)
servidor.starttls()
servidor.login('twsts761@gmail.com', 'riln iiio yhsp jtvx')

# Envia a mensagem para cada destinatário na lista
for destinatario in lista_destinatarios:
    msg = EmailMessage()
    msg['Subject'] = 'Relatório Semanal'
    msg['From'] = 'twsts761@gmail.com'
    msg['To'] = destinatario
    msg.set_content(f'Olá {destinatario}')
    servidor.send_message(msg)

# Encerra a conexão com o servidor SMTP
servidor.quit()
