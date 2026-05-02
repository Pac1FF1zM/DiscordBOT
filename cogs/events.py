from discord.ext import commands
from db import add_xp, get_user, update_level

class Events(commands.Cog):
    def __init__(self, bot):
        self.bot = bot

    @commands.Cog.listener()
    async def on_member_join(self, member):
        channel = member.guild.system_channel
        if channel:
            await channel.send(f"👋 Добро пожаловать, {member.mention}")

    @commands.Cog.listener()
    async def on_message(self, message):
        if message.author.bot:
            return

        print(f"[EVENT] {message.author} -> {message.content}")

        # 📊 XP система
        add_xp(message.author.id)

        data = get_user(message.author.id)
        if data:
            xp, level = data

            if xp >= level * 100:
                level += 1
                update_level(message.author.id, level)

                await message.channel.send(
                    f"🎉 {message.author.mention} апнул уровень {level}!"
                )

        # 🔥 ОБЯЗАТЕЛЬНО (иначе команды не работают)
        await self.bot.process_commands(message)


async def setup(bot):
    await bot.add_cog(Events(bot))