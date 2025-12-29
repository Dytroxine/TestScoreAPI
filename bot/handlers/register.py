from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from states import RegisterState
from api_client import ApiClient


router = Router()
api = ApiClient()


@router.message(Command("register"))
async def register_start(message: Message, state: FSMContext):
    await state.set_state(RegisterState.first_name)
    await message.answer("Введите имя:")


@router.message(RegisterState.first_name)
async def register_first_name(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await state.set_state(RegisterState.last_name)
    await message.answer("Введите фамилию:")


@router.message(RegisterState.last_name)
async def register_last_name(message: Message, state: FSMContext):
    data = await state.get_data()

    status = await api.register(
        telegram_id=message.from_user.id,
        first_name=data["first_name"],
        last_name=message.text,
    )

    if status == 200:
        await message.answer("✅ Регистрация успешна!")
    else:
        await message.answer("⚠️ Вы уже зарегистрированы")

    await state.clear()
