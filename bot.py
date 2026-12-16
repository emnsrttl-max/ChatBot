import discord

# ayricaliklar (intents) değişkeni botun ayrıcalıklarını depolayacak
intents = discord.Intents.default()
# Mesajları okuma ayrıcalığını etkinleştirelim
intents.message_content = True
# client (istemci) değişkeniyle bir bot oluşturalım ve ayrıcalıkları ona aktaralım
client = discord.Client(intents=intents)

@client.event
async def on_ready():
    print(f'{client.user} olarak giriş yaptık.')

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$merhaba'):
        await message.channel.send("Selam!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")
    elif message.content.startswith('görevin nedir?'):
        await message.channel.send("Ben sohbet asistanıyım! Sizinle sohbet edebilirim ve sorularınıza cevap verebilirim.")
    elif message.content.startswith('peki her soruya cevap verebilir misin?'):
        await message.channel.send("Eh! Daha yeni geliştirilmekteyim, oyüzden her soruya cevap veremem:D")    
    else:
        await message.channel.send(message.content)

client.run("BOTUNUZUN TOKEN BURADA OLMALIDIR!")
