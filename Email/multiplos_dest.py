lista_destinatarios = ['twsts761@gmail.com', 'gutasaito@gmail.com']
from email.message import EmailMessage
import smtplib
servidor = smtplib.SMTP('smtp.gmail.com', 587)
servidor.starttls()
servidor.login('twsts761@gmail.com', 'riln iiio yhsp jtvx')
msg = EmailMessage()
msg['Subject'] = 'Relatório Semanal'
msg['From'] = 'twsts761@gmail.com'
msg['To'] = ', '.join(lista_destinatarios)
msg.set_content('Segue em anexo o relatório semanal.')
servidor.send_message(msg)

