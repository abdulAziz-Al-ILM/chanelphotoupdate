import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.exceptions import TelegramBadRequest

# Loglarni sozlash
logging.basicConfig(level=logging.INFO)

# --- O'ZGARUVCHILAR ---
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID") 
ADMIN_ID = os.getenv("ADMIN_ID")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    if str(message.from_user.id) != str(ADMIN_ID):
        return
    await message.answer("Salom! Barcha rasmlarni o'chirish uchun /delete_all buyrug'ini bosing.")

@dp.message(Command("delete_all"))
async def delete_all_photos(message: Message):
    if str(message.from_user.id) != str(ADMIN_ID):
        await message.answer("Ruxsat yo'q.")
        return

    status_msg = await message.answer("🗑 Rasmlarni tozalash boshlandi...")
    count = 0

    try:
        while True:
            try:
                # Rasmni o'chirishga urinib ko'ramiz
                result = await bot.delete_chat_photo(chat_id=CHANNEL_ID)
                
                if result:
                    count += 1
                    # Telegram serverini qiynamaslik uchun 1 soniya kutamiz
                    await asyncio.sleep(1)
                else:
                    # Agar False qaytsa, demak rasm qolmadi
                    break
            
            except TelegramBadRequest as e:
                # Agar "CHAT_NOT_MODIFIED" yoki rasm yo'q degan xato bersa, to'xtatamiz
                if "chat photo is empty" in str(e).lower() or "not modified" in str(e).lower():
                    break
                else:
                    # Boshqa jiddiy xato bo'lsa
                    raise e

        await status_msg.edit_text(f"✅ Tayyor! Jami {count} ta rasm o'chirib tashlandi. Kanal topy-toza.")

    except Exception as e:
        await status_msg.edit_text(f"❌ Xatolik yuz berdi: {e}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
