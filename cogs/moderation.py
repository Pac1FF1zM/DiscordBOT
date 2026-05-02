from discord.ext import commands
import time

BAD_WORDS = ["лох", "идиот"]

class Moderation(commands.Cog):
    def __init__(self, bot):
        self.bot = bot
        self.user_messages = {}

    @commands.command()
    async def kick(self, ctx, member):
        await member.kick()
        await ctx.send(f"{member} кикнут")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        user_id = message.author.id
        now = time.time()

        # 🛡️ АНТИ-СПАМ
        if user_id not in self.user_messages:
            self.user_messages[user_id] = []

        self.user_messages[user_id].append(now)

        self.user_messages[user_id] = [
            t for t in self.user_messages[user_id]
            if now - t < 3
        ]

        if len(self.user_messages[user_id]) > 5:
            try:
                await message.author.timeout(duration=10, reason="Спам")
                await message.channel.send(
                    f"{message.author.mention} спамишь — получай мут 😏"
                )
            except:
                pass
            return

        # 🔥 ФИЛЬТР МАТА
        content = message.content.lower()

        if any(word in content for word in BAD_WORDS):
            try:
                await message.delete()
            except:
                pass

            await message.channel.send(
                f"{message.author.mention} фильтр мата 😏"
            )
            return


async def setup(bot):
    await bot.add_cog(Moderation(bot))