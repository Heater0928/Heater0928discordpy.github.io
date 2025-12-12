import discord
from discord.ext import commands

class Test(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_ready(self):
        print(f"{__name__} is online!")

    @commands.command(aliases=["晚","安晚","晚安呀","晚安哪"])
    async def 晚安(self, ctx):
        await ctx.send("晚安，主人，願您夢裡的我也會好好服侍您~")

async def setup(bot):
    await bot.add_cog(Test(bot))