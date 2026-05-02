from discord.ext import commands
from db import conn

class Basic(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.command()
    async def ping(self, ctx):
        await ctx.send("🏓 Pong!")

    @commands.command()
    async def info(self, ctx):
        await ctx.send("Я твой сервер-менеджер 😎")

    @commands.command()
    async def help(self, ctx):
        await ctx.send("Команды: !ping, !info, !top, !level, !stats @username")

    @commands.command()
    async def top(self, ctx):
        cursor = conn.cursor()

        cursor.execute("""
        SELECT user_id, messages FROM users
        ORDER BY messages DESC
        LIMIT 5
        """)

        rows = cursor.fetchall()

        if not rows:
            await ctx.send("Пока нет данных 😢")
            return

        text = "🔥 Топ игроков:\n"

        for i, (user_id, messages) in enumerate(rows, start=1):
            member = ctx.guild.get_member(user_id)
            name = member.name if member else f"User {user_id}"
            text += f"{i}. {name} — {messages} сообщений\n"

        await ctx.send(text)


async def setup(bot):
    await bot.add_cog(Basic(bot))