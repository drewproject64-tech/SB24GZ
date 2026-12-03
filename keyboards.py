from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

CALCULATOR = "🧮 ម៉ាស៊ីនគិតលេខ"
COUNTER = "📝 រាប់ពាក្យ និងអក្សរ"
CONVERTER = "📏 បម្លែងឯកតា"

MENU = ReplyKeyboardMarkup(
    keyboard=[[KeyboardButton(text=label)] for label in (CALCULATOR, COUNTER, CONVERTER)],
    resize_keyboard=True,
    input_field_placeholder="ជ្រើសរើសឧបករណ៍",
)
