# 導入Discord.py模組
import discord
# 導入commands指令模組
from discord.ext import commands

import os
import asyncio

# intents是要求機器人的權限
intents = discord.Intents.all()
# command_prefix是前綴符號，可以自由選擇($, #, &...)
bot = commands.Bot(command_prefix = ".", intents = intents)

@bot.event
# 當機器人完成啟動
async def on_ready():
    print(f"目前登入身份 --> {bot.user}")

@bot.command(aliases=["早","安早","早安呀","早安哪"])
# 輸入/早安呼叫指令
async def 早安(ctx):
    # 回覆呼嗯...人家還想睡覺...
    await ctx.send("呼嗯...人家還想睡覺...")

async def Load():
    for filename in os.listdir("./cogs"):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")

async def main():
    async with bot:
        await Load()
        await bot.start("token")

asyncio.run(main())
