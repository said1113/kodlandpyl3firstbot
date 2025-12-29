import discord
from discord.ext import commands
from config import token
from datetime import datetime
import random

intents = discord.Intents.default()
intents.message_content = True

words = [
    "algoritma", "donanım", "arayüz", "sunucu", "veritabanı", "değişken", 
    "fonksiyon", "derleyici", "internet", "siber", "yapayzeka", "verianalizi",
    
    "televizyon", "buzdolabı", "kumanda", "kulaklık", "mikrofon", "klavye", 
    "sandalye", "pencere", "kütüphane", "ayakkabı", "şemsiye", "bisiklet",

    "teleskop", "astronomi", "biyoloji", "atmosfer", "gezegen", "oksijen", 
    "ekosistem", "yanardağ", "okyanus", "fırtına", "matematik", "kimya",

    "maceraperest", "heyecanlı", "özgürlük", "gelecek", "paylaşım", "beceri",
    "kahraman", "yolculuk", "tecrübe", "başarı", "fırsat", "mutluluk"
]

client = commands.Bot(command_prefix='/', intents=intents)

current_word = None

@client.event
async def on_ready():
    print(f'Giriş yaptı:  {client.user}')

@client.command()
async def scramble(ctx):
    global current_word
    current_word = random.choice(words)
    scrambled = "".join(random.sample(current_word, len(current_word)))
    await ctx.send(f"Kelimeyi bul: **{scrambled}**")

@client.event
async def on_message(message):
    global current_word
    if message.author == client.user:
        return

    if current_word and message.content.lower() == current_word.lower():
        await message.channel.send(f"Tebrikler! Doğru bildin: **{current_word}**")
        current_word = None
        return

    if message.content.startswith(client.command_prefix):
        await client.process_commands(message)
    else:
        await message.channel.send(message.content)

@client.command()
async def about(ctx):
    await ctx.send('Bu discord.py kütüphanesi ile oluşturulmuş echo-bot!')

@client.command()
async def ctd(ctx):
    current = datetime.now()
    dtstring = current.strftime("%d/%m/%Y %H:%M:%S")
    await ctx.send(f'Şuan ki tarih ve saat: {dtstring}')


client.run(token)