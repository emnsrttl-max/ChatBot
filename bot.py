import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')

@bot.command()
async def merhaba(ctx):
    await ctx.send(f'Merhaba! Ben {bot.user}, bir Discord sohbet botuyum!')

@bot.command()
async def nasilsin(ctx):
    await ctx.send('Ben iyiyim, teşekkür ederim! Siz nasılsınız?')

@bot.command()
async def İyiyim(ctx):
    await ctx.send("Maaşallah! İyi olmanıza sevindim:)")

@bot.command()
async def kotuyum(ctx):
    await ctx.send("Neden kötü hissediyorsunuz? Belki size yardımcı olabilirim.")

@bot.command()
async def oyun_oynarmisin(ctx):
    await ctx.send("Ben bir botum, oyun oynayamam ama sizinle sohbet edebilirim!")

@bot.command()
async def bilgi_verirmisin(ctx):
    bilgi =["Ronaldo'nun doğum tarihi: 5 Şubat 1985", 
            "Messi'nin doğum tarihi: 24 Haziran 1987", 
            "Neymar'ın doğum tarihi: 5 Şubat 1992"
            "Beşiktaş en iyi taraftarıma sahip Türk futbol kulübüdür.",
            "Beşiktaş; dürüst,hak yemeyen en iyi kulüptür",]

@bot.command()
async def heh(ctx, count_heh = 5):
    await ctx.send("he" * count_heh)

bot.run("GİZLİ TOKEN BURAYA")
