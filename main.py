import asyncio

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from aiogram.types import (Message, CallbackQuery, InlineKeyboardMarkup, 
                           InlineKeyboardButton, ReplyKeyboardMarkup, 
                           KeyboardButton, ReplyKeyboardRemove)



TOKEN = "8668891010:AAEaTuNPxfJ6mlJq1hfvPXA-sRAg_KSE5kY"

dp = Dispatcher()

def get_language_keyboard() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(inline_keyboard=[
    [
        InlineKeyboardButton(text="damas",callback_data="lang_damas"),
        InlineKeyboardButton(text="cobolt",callback_data="lang_cobolt"),
        InlineKeyboardButton(text="malibu",callback_data="lang_malibu"),
    ]   
    ])



# Command handler
@dp.message(Command("start"))
async def command_start_handler(message: Message) -> None:
    await message.answer("bu tugmalar",reply_markup=get_language_keyboard())


# Run the bot
async def main() -> None:
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
          