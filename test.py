import discord
import random
from discord.ext import commands

class Test(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"{__name__} is online!")

    @commands.command(aliases=["晚","安晚","晚安呀","晚安哪"])
    async def 晚安(self, ctx):
        responses = [
        "晚安，主人，願您夢裡的我也會好好服侍您~",
        "好欸，下班收工...",
        "別睡死，記得醒來，不然我明天沒工作。",
        "床鋪已經準備好，希望主人不需要睡前搖籃曲服務。",
    ]
        await ctx.send(random.choice(responses))

    @commands.command()
    async def 占卜(self, ctx):
        responses = [
        "在測試~",
        "就說了在測試~~",
    ]
        await ctx.send(random.choice(responses))

async def setup(bot):
    await bot.add_cog(Test(bot))
