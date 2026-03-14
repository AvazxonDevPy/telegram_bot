import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command
from aiogram.types import (Message, CallbackQuery, InlineKeyboardMarkup, 
                           InlineKeyboardButton, ReplyKeyboardMarkup, 
                           KeyboardButton, ReplyKeyboardRemove)

TOKEN = "8636819547:AAEpgk-o3LvrKkg4DrZfC2sZWHbfHSPzezA"

dp = Dispatcher()



def get_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 O'zbek", callback_data="lang_uz"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang_ru"),
            InlineKeyboardButton(text="🇬🇧 English", callback_data="lang_en"),
        ]
    ])

def get_phone_keyboard(lang: str) -> ReplyKeyboardMarkup:
    button_texts = {
        "uz": "📱 Telefon raqamni yuborish",
        "ru": "📱 Отправить номер телефона",
        "en": "📱 Send phone number",
    }
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=button_texts[lang], request_contact=True)]],
        resize_keyboard=True,
        one_time_keyboard=True
    )



@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer(
        "🌐 Tilni tanlang / Выберите язык / Choose language:",
        reply_markup=get_language_keyboard()
    )

@dp.callback_query(F.data.startswith("lang_"))
async def language_chosen(callback: CallbackQuery) -> None:
    lang = callback.data.split("_")[1]

    responses = {
        "uz": "✅ O'zbek tili tanlandi!\n\n📱 Telefon raqamingizni yuboring:",
        "ru": "✅ Выбран Русский язык!\n\n📱 Отправьте ваш номер телефона:",
        "en": "✅ English selected!\n\n📱 Please send your phone number:",
    }

    await callback.message.edit_text(responses[lang])
    await callback.message.answer(
        "👇",
        reply_markup=get_phone_keyboard(lang)
    )
    await callback.answer()

@dp.message(F.contact)
async def contact_received(message: Message) -> None:
    phone = message.contact.phone_number
    name = message.contact.first_name

    await message.answer(
        f"✅ Raqam qabul qilindi!\n👤 Ism: {name}\n📞 Raqam: {phone}",
        reply_markup=ReplyKeyboardRemove()
    )



async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())