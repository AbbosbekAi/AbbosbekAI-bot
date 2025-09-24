import logging
from aiogram import Bot, Dispatcher, executor, types

API_TOKEN = "7815726204:AAFMOZ_jzRKjfZdW286kCvRbcxsXUEoudBo"

# Loglar
logging.basicConfig(level=logging.INFO)

# Bot va dispatcher
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

# Start komandasi
@dp.message_handler(commands=["start"])
async def send_welcome(message: types.Message):
    await message.reply("Salom! Men AbbosbekAI ning botiman 🤖")

# Oddiy javob
@dp.message_handler()
async def echo(message: types.Message):
    await message.answer(f"Siz yozdingiz: {message.text}")

if __name__ == "__main__":
    executor.start_polling(dp, skip_updates=True)
