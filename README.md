# Liza AI — Telegram-бот

Telegram-бот с искусственным интеллектом на базе Google Gemini.

## Возможности
- Общение с AI на русском языке.
- Контекст диалога.
- Команда /start.
- Команда /help.
- Команда /reset.
- Команда /about.

## Требования
- Python 3.12+
- Telegram Bot Token от @BotFather
- Gemini API Key от Google AI Studio

## Настройка

Создай файл `.env` и добавь в него:

TELEGRAM_BOT_TOKEN=твой_токен_бота
GEMINI_API_KEY=твой_ключ_gemini
GEMINI_MODEL=gemini-3.5-flash-lite

## Запуск

Установи зависимости:

pip install -r requirements.txt

Запусти бота:

python bot.py

## Безопасность

Не публикуй файл `.env` и не передавай никому свои API-ключи.