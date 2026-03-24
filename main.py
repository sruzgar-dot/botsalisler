
import discord
from discord.ext import commands
# import * - kütüphanedeki tüm dosyaları içe aktarmanın hızlı bir yoludur
from nebiliyim import *
from  bot_mantik import *




intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)


@bot.event
async def on_ready():
    print(f'{bot.user} olarak giriş yaptık')


# Bot bir mesaj aldığında, aynı kanalda mesaj gönderecek!
@bot.event
async def on_message(message):
    if message.author == bot.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send('Selam! Ben bir botum!')
    elif message.content.startswith('$smile'):
        await message.channel.send(emoji_olusturucu())
    elif message.content.startswith('$coin'):
        await message.channel.send(yazi_tura())
    elif message.content.startswith('$pass'):
        await message.channel.send(sifre_olusturucu(10))
    

@bot.command()
async def detect(ctx):

    if ctx.message.attachments:
        await ctx.send('Algılama başarılı! Bir dosya algılandı.')
        for attachment in ctx.message.attachments:
            filename = attachment.filename
            filepath = f'M7L1/images{filename}'
            await attachment.save(filepath)   
            name , score = predict_image(filepath, 'M7L1/keras_model.h5','M7L1/labels.txt')      
            await ctx.send(name, score)                                                                                                                                                                                          
    else:
        await ctx.send('Algılama başarısız! Lütfen bir dosya ekleyin.')

bot.run('')
