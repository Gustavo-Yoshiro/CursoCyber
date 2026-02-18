from telegram import Update 
from telegram.ext import Application, CommandHandler, MessageHandler, filters 

sim = 0
nao = 0
total = 0
votando = False

# Função para responder ao comando /start 
async def start(update: Update, context) -> None: 
   await update.message.reply_text("Olá! Eu sou um bot simples. Envie-me uma mensagem e eu a repetirei. \n \nPara ver todos os comandos digite /help") 
 
# Função para repetir mensagens de texto 
async def echo(update: Update, context) -> None:
    global sim
    global nao
    global total  
    global votando
    user_message = update.message.text 
    if votando:
        votando= False
        if user_message == "Sim" or user_message== "sim":
            sim += 1
            total+=1
            await update.message.reply_text('Voto resgistrado!')
        elif user_message in ['não','Não','nao','Nao']:
            nao +=1 
            total+=1
            await update.message.reply_text('Voto resgistrado!')
        else:
            await update.message.reply_text('Digite uma escolha válida!')
            await update.message.reply_text('Gostou do bot?\nResposta: Sim ou Não')
            votando = True
            return
    elif user_message == "Oi" or user_message== "oi":
        await update.message.reply_text('Como você está?')
    else:
        await update.message.reply_text(f"Você disse: {user_message}\n\nDigite /help para ver todos os comandos!") 
   

async def help(update: Update,context)-> None:
    await update.message.reply_text("Comandos disponíveis: \n  /start - Mensagem inicial\n  /help - Lista todos os comandos\n  /hello - Responde Olá, mundo!\n  /foto - Envia uma foto\n  /audio - Envia um áudio\n  /votar - Abre a votação \n  /resultado - Resultado da votação")

async def ola(update: Update,context)-> None:
   await update.message.reply_text('Olá,mundo!')

async def imagem(update: Update, context)-> None:
   await update.message.reply_photo("th.jpg") 

async def audio(update: Update, context)-> None:
   await update.message.reply_audio("mickey-ai-que-dilica.mp3") 

async def votar(update: Update, context)-> None:
   global votando
   await update.message.reply_text('Gostou do bot?\nResposta: Sim ou Não')
   votando = True

async def resultado(update: Update, context)-> None:
    
    await update.message.reply_text(
    f'Resultado:\n  Sim - {sim} ({sim*100/total if total != 0 else 0}%)\n  Não - {nao} ({nao*100/total if total != 0 else 0}%)'
)

# Configuração e execução do bot 
def main(): 
   # Insira o token do seu bot aqui 
   token = "7043049373:AAErrO95Kh9oXSpNuKI92k2kUs1hqLtMnJk" 
 
   # Cria a aplicação 
   application = Application.builder().token(token).build() 
 
   # Registra os handlers 
   application.add_handler(CommandHandler("start", start))  # Responde ao /start 
   application.add_handler(CommandHandler("help",help))
   application.add_handler(CommandHandler("hello",ola))
   application.add_handler(CommandHandler("foto",imagem))
   application.add_handler(CommandHandler("audio",audio))
   application.add_handler(CommandHandler("votar",votar))
   application.add_handler(CommandHandler("resultado",resultado))
   application.add_handler(MessageHandler(filters.TEXT, echo))  # Repete mensagens de texto 

   print("Bot está rodando...") 
   application.run_polling() 

main()