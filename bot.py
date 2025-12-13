# 導入Discord.py模組
import discord
# 導入commands指令模組
from discord.ext import commands, tasks
import os
import asyncio
from itertools import cycle

# intents是要求機器人的權限
intents = discord.Intents.all()
# command_prefix是前綴符號,可以自由選擇($, #, &...)
bot = commands.Bot(command_prefix = "/", intents = intents)

bot_statuses = cycle(["在睡覺...", "摸魚中,主人別一直派工作", "嗚嗚嗚摸魚被主人抓到", "試圖假裝認真工作..."])

@tasks.loop(seconds=10)
async def change_bot_status():
    await bot.change_presence(activity=discord.Game(next(bot_statuses)))

@bot.event
# 當機器人完成啟動
async def on_ready():
    await bot.tree.sync()
    print("Slash commands synced")
    print(f"目前登入身份 --> {bot.user}")
    change_bot_status.start()
    try:
        synced_commands = await bot.tree.sync()
        print(f"Synced {len(synced_commands)} commands.")
    except Exception as e:
        print("An error with syncing application commands has occurred: ", e)

@bot.tree.command(name="hello", description="Says hello back to the person who ran the command.")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"{interaction.user.mention} Hello there!")

@bot.command(aliases=["早","安早","早安呀","早安哪"])
# 輸入/早安呼叫指令
async def 早安(ctx):
    # 回覆呼嗯...人家還想睡覺...
    await ctx.send("呼嗯...人家還想睡覺...")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
COGS_DIR = os.path.join(BASE_DIR, "cogs")

async def Load():
    if not os.path.isdir(COGS_DIR):
        raise FileNotFoundError(f"找不到 cogs 資料夾：{COGS_DIR}")

    for filename in os.listdir(COGS_DIR):
        if filename.endswith(".py"):
            await bot.load_extension(f"cogs.{filename[:-3]}")


async def main():
    async with bot:
        await Load()
        await bot.start("token")

asyncio.run(main())
