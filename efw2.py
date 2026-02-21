import asyncio
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher,F
from aiogram.filters import Command
from aiogram.types import Message
from buttons import menu,kurslar
from hasd import TOKEN

load_dotenv()
bot=Bot(token=TOKEN)
TOKEN = getenv("TOKEN")
adid= int(getenv("id"))
dp = Dispatcher()


# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(f"Salom {message.from_user.full_name}\nMenulardan birini tanla.",reply_markup=menu)


@dp.message(F.text=="🤖 botimiz haqida malumot")
async def about(msg:Message):
    await msg.answer("""bu bot sizga o'z kasbining ustalarini topib beradi sunchaki kasblar degan buyruqni bosing""")



@dp.message(F.text=="📚Kurslar")
async def courses(msg:Message):
    await msg.answer("bizning kasb ustalari",y_markup=kurslar)


@dp.message(F.text=="🔙Orqaga")
async def back(msg:Message):
    await msg.answer("Asosiy menyu",reply_markup=menu)

@dp.message(F.text=="👉kasblar")
async def kiber(msg:Message):
    await msg.answer("kasblarimiz",reply_markup=kurslar)

@dp.message(F.text=="📍Lokatsiya")
async def afst(msg:Message):
    await msg.answer("")
    await msg.answer_location(40.49741049229192, 68.76728902020744)

@dp.message(F.contact)
async def fast(msg:Message):
    number=msg.contact.phone_number
    name=msg.contact.full_name
    contact=msg.from_user.username
    matn=(F"""yangi foydalanuvchi 
ism: {name}
user name: {contact}
nomer: {number}
""")

    await bot.send_message(text=matn,chat_id=adid)
    await msg.answer("")


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())