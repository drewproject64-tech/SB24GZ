# Khmer Daily Tools

A standalone Khmer-language Telegram utility bot: calculator, text counter and unit converter. No promotions, external redirects or user-data collection. Text word count is whitespace-based, not Khmer linguistic segmentation.

## Setup
1. Python 3.12: `pip install -r requirements.txt`.
2. Set `BOT_TOKEN` in the environment (never commit it).
3. Run `python bot.py`.
4. Set a neutral utility profile picture through BotFather. Startup sets bot name, short description, full description and commands.

## Render
Create a background worker from this repo with `pip install -r requirements.txt` as build command and `python bot.py` as start command, or use the included Blueprint (paid Starter worker). Set BOT_TOKEN as a secret. Run only one polling instance.

## Tests
`python -m unittest discover -s tests -v`

## Advertising
Promote only the actual independent utility service, consistently before and after review. Telegram approval is not guaranteed. If the existing username or branding is connected to gambling, use a genuinely separate neutral bot instead.
