import smtplib

servidor = smtplib.SMTP('smtp.gmail.com', 587)
servidor.starttls()
servidor.login('twsts761@gmail.com', 'riln iiio yhsp jtvx')
mensagem = "Subject: Teste\n\nE-mail enviado pelo Python."
servidor.sendmail('twsts761@gmail.com', 'twsts761@gmail.com', mensagem)
servidor.quit()