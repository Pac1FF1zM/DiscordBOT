from discord.ext import commands
from db import get_user

class Levels(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def level(self, ctx):
        data = get_user(ctx.author.id)

        if not data:
            await ctx.send("У тебя пока нет данных 😢")
            return

        xp, level = data
        await ctx.send(f"Уровень: {level}, XP: {xp}")

    @commands.command()
    async def stats(self, ctx, member: commands.MemberConverter = None):
        member = member or ctx.author

        data = get_user(member.id)

        if not data:
            await ctx.send("Нет данных 😢")
            return

        xp, level = data

        await ctx.send(
            f"📊 Статистика {member.name}:\n"
            f"Уровень: {level}\n"
            f"XP: {xp}"
        )


async def setup(bot):
    await bot.add_cog(Levels(bot))