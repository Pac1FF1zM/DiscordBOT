import discord
from discord.ext import commands
from config import TOKEN
from db import init_db, add_xp, get_user, update_level
import time

BAD_WORDS = ["лох", "идиот",'гандон','педик','пидорас','пидарас','пидрила','хуила','еблан','ебан','чмо']

intents = discord.Intents.default()
intents.message_content = True
intents.members = True

bot = commands.Bot(
    command_prefix="!",
    intents=intents,
    help_command=None
)

user_messages = {}

@bot.event
async def on_ready():
    print(f"Logged in as {bot.user}")
    init_db()

    await bot.load_extension("cogs.commands")
    await bot.load_extension("cogs.levels")

@bot.event
async def on_message(message):
    if message.author.bot:
        return

    user_id = message.author.id
    content = message.content.lower()
    now = time.time()

    # 🛡️ анти-спам
    if user_id not in user_messages:
        user_messages[user_id] = []

    user_messages[user_id].append(now)

    user_messages[user_id] = [
        t for t in user_messages[user_id]
        if now - t < 5
    ]

    if len(user_messages[user_id]) > 5:
        try:
            await message.author.timeout(duration=10, reason="Спам")
            await message.channel.send(
                f"{message.author.mention} спамишь — мут 😏"
            )
        except:
            pass
        return

    # 🔥 фильтр мата
    if any(word in content for word in BAD_WORDS):
        try:
            await message.delete()
        except:
            pass

        await message.channel.send(
            f"{message.author.mention} фильтр мата 😏"
        )
        return

    # 📊 XP
    add_xp(user_id)

    data = get_user(user_id)
    if data:
        xp, level = data

        if xp >= level * 100:
            level += 1
            update_level(user_id, level)

            await message.channel.send(
                f"🎉 {message.author.mention} апнул уровень {level}!"
            )

    # ✅ команды (ОДИН раз)
    await bot.process_commands(message)


bot.run(TOKEN)