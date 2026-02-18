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
msg.add_alternative("""
 <html>
    <body>
        <h1>Relatório Semanal</h1>
        <p>Confira os resultados no anexo.</p>
    </body>
 </html>
 """, subtype='html')
servidor.send_message(msg)
