from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

menu=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="🤖 botimiz haqida malumot")],
    [KeyboardButton(text="🎁 birinchi qoshilganingizga bonus"),KeyboardButton(text="👉kasblar")],
    [KeyboardButton(text="👮‍♂️ adminga murojat",request_contact=True),KeyboardButton(text="📍bizning manzil")]
],resize_keyboard=True)


kurslar=ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="👩‍🔧mantyorlik"),KeyboardButton(text="👷‍♂️svarchiklik")],
    [KeyboardButton(text="👷‍♂️ustachlik"),KeyboardButton(text="👨‍💻telefon usatlik")],
    [KeyboardButton(text="🧑‍💻 kampyuter ustasi"),KeyboardButton(text="👩‍🏫 televizor ustasi")],
    [KeyboardButton(text="🔙Orqaga")]
],resize_keyboard=True)