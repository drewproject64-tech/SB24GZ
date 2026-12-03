import os

NAME = "Khmer Daily Tools"
ABOUT = "ឧបករណ៍ប្រចាំថ្ងៃ៖ គិតលេខ រាប់អក្សរ និងបម្លែងឯកតា។"
DESCRIPTION = "ឧបករណ៍ប្រើប្រាស់ប្រចាំថ្ងៃជាភាសាខ្មែរ។ អ្នកអាចគិតលេខ រាប់ពាក្យតាមចន្លោះ និងអក្សរ ឬបម្លែងឯកតាប្រវែង ទម្ងន់ និងសីតុណ្ហភាព។ ចុច Start ដើម្បីចាប់ផ្តើម។"

def get_token():
    token = os.environ.get("BOT_TOKEN", "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN environment variable is required")
    return token
