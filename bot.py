import os
import threading
from flask import Flask
import discord
from discord.ext import commands

app = Flask(__name__)

@app.route("/")
def home():
    return "Bot is running!"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)

VOICE_CHANNEL_ID = int(os.environ["VOICE_CHANNEL_ID"])

@bot.event
async def on_ready():
    print(f"Bot da online: {bot.user}")
    channel = bot.get_channel(VOICE_CHANNEL_ID)
    if channel and isinstance(channel, discord.VoiceChannel):
        if not discord.utils.get(bot.voice_clients, guild=channel.guild):
            await channel.connect()
            print(f"Da vao room: {channel.name}")

if __name__ == "__main__":
    threading.Thread(target=run_web, daemon=True).start()
    bot.run(os.environ["DISCORD_TOKEN"])
