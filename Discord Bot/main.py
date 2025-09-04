import discord
import random
import asyncio 
from txt import text
from txt import lst
from discord.ext import commands, tasks
import keep_alive
from hentai import hentai

from discord.ext import commands

client = commands.Bot(command_prefix = '!')

#GENERAL SHIZZZ
@client.event
async def on_ready():
  print('Ready')

@client.command()
async def hello(ctx):
    await ctx.send('Hello there!')

@client.command()
async def ping(ctx):
  await ctx.send(f'Your IQ: `{round(client.latency * 1000)}`')

@client.command(aliases = ['user', 'info'])
async def profile(ctx, member: discord.Member):
  descs = ["gu eater mara" , "noob ka baccha noob" , "gandu" , "chuter bal" , "gu hater"]
  embed = discord.Embed(title = member.name , description = random.choice(descs) , color = discord.Colour.red())
  embed.add_field(name = "ID" , value = member.id , inline = True)  
  await ctx.send(embed = embed) 

@client.command()
async def n0b(ctx):
  await ctx.send('na tor baap')

@client.command()
async def _daud(ctx, *, question):
    responses = ['yes b0ss',
                 'It is decidedly so.',
                 'Without a doubt.',
                 'Yes - definitely',
                 'You may rely on it',
                 'As I see it, yes.',
                 'Most likely',
                 'Outlook good.',
                 'Yes.',
                 'Signs point to yes.',
                 'Reply hazy, try again.',
                 'Ask again later.',
                 'Better not tell you now.',
                 'Cannot predict now',
                 'Concentrate and ask again.',
                 "Don't count on it.",
                 'My reply is no.',
                 'My sources say no.',
                 'Outlook not so good.',
                 'Very doubtful.']
    await ctx.send(f'Question: {question}\nAnswer: {random.choice(responses)}')

@client.command()
async def gu(ctx):
    await ctx.send(":poop: :yawning_face: :yum:")

@client.command()
async def helpme(ctx):
  await ctx.send("```The following commands are available:\n   1)Hello\n   2)gu\n   3)ping\n   4)n0b\n   5)kick\n   6)ban\n   7)clear\n   8)summon\n```")


#SPECIAL COMMANDS
@client.command()
@commands.has_permissions(administrator=True)
async def clear(ctx, amount=2):
    await ctx.channel.purge(limit=amount)
  
@client.command()
@commands.has_permissions(administrator=True)
async def kick(ctx, member : discord.Member, *, reason=None):
    await member.kick(reason=reason)
    embed = discord.Embed(description = f"_**{member.mention} has been kicked**_ :white_check_mark:", color = discord.Colour.green())
    await ctx.send(embed = embed)
    
@client.command()
@commands.has_permissions(administrator=True)
async def ban(ctx, member : discord.Member, *, reason=None):
    await member.ban(reason=reason)
    embed = discord.Embed(description = f"_**{member.mention} has been banned**_ :white_check_mark:", color = discord.Colour.yellow())
    await ctx.send(embed = embed)

@client.command()
@commands.has_permissions(administrator=True)
async def summon(ctx, user : discord.Member):
  channel = client.get_channel(817777100043583508)
  await ctx.send("ok then lol")
  for i in range(2000):
    await channel.send(user.mention)

@client.command(pass_context=True)
async def giverole(ctx, user: discord.Member, role: discord.Role):
      await user.add_roles(role)


#STRYKER.TXT VERSES

@client.command()
async def insult(ctx):
  await ctx.send(f'{random.choice(lst)}')

@tasks.loop(hours=25)
async def verse():
    x = random.randint(0,418)
    first = random.randint(1,23)
    second = random.randint(1,60)
    
    message_channel = client.get_channel(692376301759234049)
    print('message sent')
    await message_channel.send(f'**_"{lst[x]}"_**\n **_"{lst[x+1]}"_**\n **_"{lst[x+2]}"_**\n **_"{lst[x+3]}"_**\n \n _strYker.txt | Verse {first}:{second}_')
  
@verse.before_loop
async def before():
    await client.wait_until_ready()
    print("Finished waiting")

verse.start()

keep_alive.keep_alive()
client.run('#')


