from aiogram import Router
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from aiogram.filters import Command
from states import ScoreState
from api_client import ApiClient

router = Router()
api = ApiClient()

SUBJECTS = ["Математика", "Русский", "Физика", "Химия", "Информатика"]  # пример

@router.message(Command("enter_scores"))
async def enter_scores_start(message: Message, state: FSMContext):
    keyboard = "\n".join(f"{i+1}. {s}" for i, s in enumerate(SUBJECTS))
    await message.answer(f"Выберите предмет, отправив его номер:\n{keyboard}")
    await state.set_state(ScoreState.subject)

@router.message(ScoreState.subject)
async def enter_scores_subject(message: Message, state: FSMContext):
    try:
        index = int(message.text) - 1
        subject = SUBJECTS[index]
    except (ValueError, IndexError):
        await message.answer("Неверный номер. Попробуйте ещё раз.")
        return

    await state.update_data(subject=subject)
    await state.set_state(ScoreState.score)
    await message.answer(f"Введите балл по предмету {subject}:")

@router.message(ScoreState.score)
async def enter_scores_value(message: Message, state: FSMContext):
    try:
        score_value = int(message.text)
        if not (0 <= score_value <= 100):
            raise ValueError
    except ValueError:
        await message.answer("Балл должен быть числом от 0 до 100. Попробуйте ещё раз.")
        return

    data = await state.get_data()
    subject = data["subject"]

    status = await api.add_score(
        telegram_id=message.from_user.id,
        subject=subject,
        score=score_value
    )

    if status == 200:
        await message.answer(f"✅ Балл по {subject} сохранён!")
    elif status == 404:
        await message.answer("⚠️ Студент не найден. Зарегистрируйтесь через /register")
    else:
        await message.answer(f"⚠️ Ошибка при сохранении балла. Код: {status}")

    await state.clear()


@router.message(Command("view_scores"))
async def view_scores(message: Message):
    scores = await api.get_scores(message.from_user.id)
    if not scores:
        await message.answer("У вас пока нет баллов.")
        return

    msg = "\n".join(f"{subj}: {val}" for subj, val in scores.items())
    await message.answer(f"Ваши баллы:\n{msg}")
