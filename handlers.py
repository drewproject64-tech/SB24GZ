from aiogram import F, Router
from aiogram.enums import ChatType
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import Message
from keyboards import MENU, CALCULATOR, COUNTER, CONVERTER
from utilities import calculate, count_text, convert

router = Router()
router.message.filter(F.chat.type == ChatType.PRIVATE)

class Tool(StatesGroup):
    calculator = State()
    counter = State()
    converter = State()

WELCOME = "សូមស្វាគមន៍មកកាន់ Khmer Daily Tools! ជ្រើសរើសឧបករណ៍មួយខាងក្រោម។"
HELP = ("ជ្រើសរើសម៉ាស៊ីនគិតលេខ ហើយផ្ញើ 12 × 3។ "
        "សម្រាប់រាប់ពាក្យ និងអក្សរ សូមផ្ញើអត្ថបទ។ "
        "សម្រាប់បម្លែងឯកតា សូមផ្ញើ 5 km to m ឬ 25 c to f។ "
        "ប្រើ /cancel ដើម្បីត្រឡប់ទៅម៉ឺនុយ។")
UNITS_HELP = ("ផ្ញើឯកតាដែលចង់បម្លែង ដូចជា 5 km to m ឬ 25 c to f។\n"
              "ប្រវែង: mm, cm, m, km, in, ft, mi\n"
              "ទម្ងន់: mg, g, kg, lb, oz\n"
              "សីតុណ្ហភាព: c, f, k")

@router.message(CommandStart())
@router.message(Command("cancel"))
async def start(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(WELCOME, reply_markup=MENU)

@router.message(Command("help"))
async def help_command(message: Message, state: FSMContext):
    await state.clear()
    await message.answer(HELP, reply_markup=MENU)

@router.message(F.text == CALCULATOR)
async def calculator_menu(message: Message, state: FSMContext):
    await state.set_state(Tool.calculator)
    await message.answer("ផ្ញើលេខសម្រាប់គណនា។ ឧទាហរណ៍: 12 + 3 ឬ 25 / 5", reply_markup=MENU)

@router.message(F.text == COUNTER)
async def counter_menu(message: Message, state: FSMContext):
    await state.set_state(Tool.counter)
    await message.answer("ផ្ញើអត្ថបទដើម្បីរាប់ពាក្យតាមចន្លោះ អក្សរ និងបន្ទាត់។", reply_markup=MENU)

@router.message(F.text == CONVERTER)
async def converter_menu(message: Message, state: FSMContext):
    await state.set_state(Tool.converter)
    await message.answer(UNITS_HELP, reply_markup=MENU)

@router.message(F.text.startswith("/"))
async def unknown_command(message: Message):
    await message.answer("សូមប្រើ /start, /help ឬ /cancel។", reply_markup=MENU)

@router.message(Tool.calculator, F.text)
async def calculate_input(message: Message):
    try:
        result = calculate(message.text)
    except (ValueError, ArithmeticError):
        await message.answer("ទម្រង់មិនត្រឹមត្រូវ ឬមិនអាចគណនាបាន។ សាកល្បង 12 + 3 ឬ 25 / 5។")
        return
    await message.answer(f"លទ្ធផល: {result}", reply_markup=MENU)

@router.message(Tool.counter, F.text)
async def counter_input(message: Message):
    words, chars, lines = count_text(message.text)
    await message.answer(f"ពាក្យ (តាមចន្លោះ): {words}\nអក្សរ (រួមទាំងចន្លោះ): {chars}\nបន្ទាត់: {lines}", reply_markup=MENU)

@router.message(Tool.converter, F.text)
async def conversion_input(message: Message):
    try:
        result = convert(message.text)
    except (ValueError, ArithmeticError):
        await message.answer("មិនអាចបម្លែងបាន។\n" + UNITS_HELP)
        return
    await message.answer(f"លទ្ធផល: {result}", reply_markup=MENU)

@router.message()
async def fallback(message: Message):
    await message.answer("សូមជ្រើសរើសឧបករណ៍ ឬផ្ញើអត្ថបទ។ ប្រើ /help សម្រាប់ជំនួយ។", reply_markup=MENU)
