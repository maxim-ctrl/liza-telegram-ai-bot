# Liza AI — Telegram-бот для Windows

## Требования
- Python 3.12
- Токен Telegram-бота от @BotFather
- OpenAI API key с настроенным API billing

Подписка ChatGPT и оплата OpenAI API — разные вещи.

## Установка на Windows

Откройте CMD или PowerShell в папке проекта и выполните:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Скопируйте `.env.example` в `.env` (в Проводнике можно создать копию и назвать её `.env`).
Откройте `.env` в Блокноте и вставьте свои значения вместо примеров:

- `TELEGRAM_BOT_TOKEN` — новый токен от BotFather
- `OPENAI_API_KEY` — ключ с https://platform.openai.com/api-keys

Не отправляйте токены в чаты и никому их не показывайте.

Запуск:

```powershell
.\.venv\Scripts\python.exe bot.py
```

Пока окно терминала открыто, бот работает. Для остановки нажмите Ctrl+C.

## Команды бота
- `/start` — начать
- `/help` — помощь
- `/about` — информация
- `/reset` — очистить историю диалога

История хранится только в оперативной памяти и сбрасывается при перезапуске.
