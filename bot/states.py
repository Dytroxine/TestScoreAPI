from aiogram.fsm.state import StatesGroup, State


class RegisterState(StatesGroup):
    first_name = State()
    last_name = State()


class ScoreState(StatesGroup):
    subject = State()
    score = State()
