import asyncio
from telegram.ext import Application
from config import BOT_TOKEN

async def test():
    app = Application.builder().token(BOT_TOKEN).build()
    await app.initialize()
    bot_info = await app.bot.get_me()
    print(f"BOT_INFO_OK: @{bot_info.username} ({bot_info.first_name})")
    await app.shutdown()

if __name__ == "__main__":
    asyncio.run(test())
