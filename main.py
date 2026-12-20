import discord
import os

client = discord.Client(
    intents=discord.Intents.default()
)

@client.event
async def on_ready():
    print(f"BOTUL ESTE ONLINE: {client.user}")

client.run(os.environ["DISCORD_TOKEN"])
