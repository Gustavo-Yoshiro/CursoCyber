from email.message import EmailMessage
import smtplib
servidor = smtplib.SMTP('smtp.gmail.com', 587)
servidor.starttls()
servidor.login('twsts761@gmail.com', 'riln iiio yhsp jtvx')
msg = EmailMessage()
msg['Subject'] = 'Relatório Semanal'
msg['From'] = 'twsts761@gmail.com'
msg['To'] = 'twsts761@gmail.com'
msg.set_content('Segue em anexo o relatório semanal.')
with open('relatorio.pdf', 'rb') as arquivo:
    conteudo = arquivo.read()
    msg.add_attachment(conteudo, 
maintype='application', subtype='pdf', 
filename='relatorio.pdf')
servidor.send_message(msg)

