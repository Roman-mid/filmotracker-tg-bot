
from aiogram import Router, types
from constants.commands import help_tuple
from constants.start_user_message import start_user_message
from constants.lang_content import lang_content
from pathlib import Path
from aiogram.types import FSInputFile
from utils.create_main_menu import create_main_menu

router = Router()

@router.message(lambda msg: msg.text in help_tuple)
async def help(message: types.Message, user):

  image_path = Path(__file__).parent.parent / "files" / "bot_menu.bmp"
  imaage = FSInputFile(image_path)

  user_name = user.user_name
  user_lang = user.user_lang

  help_message = start_user_message.get(user_lang, start_user_message['en'])['hello'](user_name)
  help = lang_content.get(user_lang, lang_content['en'])['button']['help']


  main_kb = create_main_menu(user_lang)

  await message.answer_photo(imaage, caption=help_message,  parse_mode='HTML')
  await message.answer(text=f'⬆️ {help } ⬆️', reply_markup=main_kb)

