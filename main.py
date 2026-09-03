import discord
from discord.ext import commands
import logging
from dotenv import load_dotenv
import os
import boto3          # NEW
import json           # NEW
import asyncio         # NEW

load_dotenv()
token = os.getenv('DISCORD_TOKEN')

handler = logging.FileHandler(filename='discord.log', encoding='utf-8', mode='w')
intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(command_prefix='!', intents=intents)

secret_role = "kitty cat"

# NEW: Bedrock client setup
bedrock = boto3.client("bedrock-runtime", region_name="us-east-1")

def get_cat_response(prompt: str) -> str:
    body = {
        "anthropic_version": "bedrock-2023-05-31",
        "max_tokens": 300,
        "system": "You are CatBot, a playful Discord bot cat. Respond in a fun, slightly catty way, occasionally working in 'meow'. Keep responses under 3 sentences.",
        "messages": [{"role": "user", "content": prompt}]
    }
    response = bedrock.invoke_model(
        modelId="us.anthropic.claude-haiku-4-5-20251001-v1:0",
        body=json.dumps(body)
    )
    result = json.loads(response["body"].read())
    return result["content"][0]["text"]

async def ask_catbot(prompt: str) -> str:
    return await asyncio.to_thread(get_cat_response, prompt)
# END NEW

@bot.event
async def on_ready():
    print(f"meow meow meow meow meow meow, I am {bot.user.name}")

@bot.event
async def on_member_join(member):
    await member.send(f"Welcome meow to meow the meow server meow {member.name}")

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # NEW: AI response when the bot is mentioned
    if bot.user.mentioned_in(message) and not message.mention_everyone:
        # Strip the mention text out so it's not included in the prompt sent to the model
        prompt = message.content.replace(f"<@{bot.user.id}>", "").strip()
        if prompt:
            async with message.channel.typing():
                reply = await ask_catbot(prompt)
            await message.reply(reply)
            return  # don't also trigger meow matching below on the same message
    # END NEW

    if "meow" in message.content.lower():
        await message.channel.send(f"{message.author.mention} MEOW MEOW MEOW")
    if "meow meow" in message.content.lower():
        await message.channel.send(f"{message.author.mention} =^._.^=")

    await bot.process_commands(message)

@bot.command()
async def hello(ctx):
    await ctx.send(f"Hello {ctx.author.mention}!")

@bot.command()
async def assign(ctx):
    role = discord.utils.get(ctx.guild.roles, name= secret_role)
    if role:
        await ctx.author.add_roles(role)
        await ctx.send(f"{ctx.author.mention} is now assigned to {secret_role}")
    else:
        await ctx.send("Role does not exist")

@bot.command()
async def dm(ctx, *, msg):
    await ctx.author.send(f"You said {msg}")

@bot.command()
async def reply(ctx):
    await ctx.reply("This is a reply to your message meow meow")

@bot.command()
async def poll(ctx, *, question):
    embed = discord.Embed(title="New Poll", description=question)
    poll_message = await ctx.send(embed=embed)
    await poll_message.add_reaction("🐱‍💻")
    await poll_message.add_reaction("🐱‍🐉")
    await poll_message.add_reaction("🐱")

@bot.command()
@commands.has_role(secret_role)
async def secret(ctx):
    await ctx.send("Welcome to the club!")

@secret.error
async def secret_error(ctx, error):
    if isinstance(error, commands.MissingRole):
        await ctx.send("You do not have permission to do that")

bot.run(token, log_handler=handler, log_level=logging.DEBUG)