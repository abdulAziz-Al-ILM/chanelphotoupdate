import asyncio
import logging
import os
import sys
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import Message

# Loglarni sozlash
logging.basicConfig(level=logging.INFO)

# --- O'ZGARUVCHILARNI OLISH ---
# Railway Variables bo'limida kiritiladigan nomlar:
BOT_TOKEN = os.getenv("BOT_TOKEN")
CHANNEL_ID = os.getenv("CHANNEL_ID") # Masalan: -1001234567890
ADMIN_ID = os.getenv("ADMIN_ID")     # Sizning telegram ID raqamingiz

# Bot va Dispatcherni yaratish
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: Message):
    # Faqat siz (Admin) ishlata olasiz
    if str(message.from_user.id) != str(ADMIN_ID):
        return
    
    await message.answer(
        "Salom! Kanal rasmini o'chirish uchun /delete_photo buyrug'ini yuboring."
    )

@dp.message(Command("delete_photo"))
async def delete_channel_photo(message: Message):
    # Xavfsizlik: buyruqni faqat siz bera olasiz
    if str(message.from_user.id) != str(ADMIN_ID):
        await message.answer("Sizga bu buyruqni ishlatishga ruxsat yo'q.")
        return

    try:
        # Kanal rasmini o'chirishga urinish
        result = await bot.delete_chat_photo(chat_id=CHANNEL_ID)
        
        if result:
            await message.answer("✅ Muvaffaqiyatli! Kanal profil rasmi o'chirib tashlandi.")
        else:
            await message.answer("⚠️ Rasm o'chirilmadi. Balki rasmning o'zi yo'qdir?")
            
    except Exception as e:
        # Xatolik yuz bersa (masalan, bot admin emas)
        await message.answer(f"❌ Xatolik yuz berdi:\n\n{e}\n\nBot kanalda 'Change Channel Info' huquqiga ega ekanligini tekshiring.")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Bot to'xtatildi")
