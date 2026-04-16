from aiogram import Router, types
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from .utils import FindCallback
from constants.commands import langs_tuple, user_languages
from constants.lang_content import lang_content
from utils.create_main_menu import create_main_menu

router = Router()

@router.message(lambda msg: msg.text in langs_tuple)
async def show_lang_settings(message: types.Message, user):

  user_lang = user.user_lang
  msg_title = user_languages.get(user_lang, user_languages['en'])['title']
  choose_lang = lang_content.get(user_lang, lang_content['en'])['button']['choose_language']


  keyboard_rows = []
  main_kb = create_main_menu(user_lang)


  for key in user_languages:
    keyboard_rows.append([
      InlineKeyboardButton(
        text=user_languages[key]['label'], 
        callback_data=FindCallback(
          action='update_user_lang',
          lang=key
        ).pack()
      ),
    ])

  kb = InlineKeyboardMarkup(inline_keyboard=keyboard_rows)

  await message.answer(text=msg_title, reply_markup=kb)
  await message.answer(text=f'⬆️ {choose_lang } ⬆️', reply_markup=main_kb)
