import asyncio
import logging
import os
from collections import defaultdict, deque

from aiogram import Bot, Dispatcher, F
from aiogram.filters import Command, CommandStart
from aiogram.types import Message
from dotenv import load_dotenv
from google import genai

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not TELEGRAM_BOT_TOKEN or not GEMINI_API_KEY:
    raise RuntimeError("Проверь ключи в файле .env")

logging.basicConfig(level=logging.INFO)

bot = Bot(token=TELEGRAM_BOT_TOKEN)
dp = Dispatcher()
client = genai.Client(api_key=GEMINI_API_KEY)

histories = defaultdict(lambda: deque(maxlen=12))

SYSTEM_PROMPT = (
    "Ты Liza — полезный, вежливый и понятный AI-помощник. "
    "Отвечай на языке пользователя и объясняй сложное простыми словами."
)


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer(
        "Привет! Я Liza — твой AI-помощник. "
        "Напиши мне вопрос, и я постараюсь помочь."
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer(
        "Просто отправь мне вопрос.\n"
        "/reset — очистить историю.\n"
        "/about — информация о боте."
    )


@dp.message(Command("about"))
async def about(message: Message):
    await message.answer("Liza AI — персональный AI-помощник.")


@dp.message(Command("reset"))
async def reset(message: Message):
    histories.pop(message.from_user.id, None)
    await message.answer("История очищена. Начнём заново!")


@dp.message(F.text)
async def chat(message: Message):
    user_id = message.from_user.id
    history = histories[user_id]
    history.append({"role": "user", "content": message.text})

    conversation = SYSTEM_PROMPT + "\n\n"

    for item in history:
        role = "Пользователь" if item["role"] == "user" else "Лиза"
        conversation += f"{role}: {item['content']}\n"

    try:
        response = None

        for attempt in range(3):
            try:
                response = await client.aio.models.generate_content(
                    model=MODEL,
                    contents=conversation,
                )
                break

            except Exception as error:
                if "503" not in str(error) or attempt == 2:
                    raise

                await asyncio.sleep(2 ** (attempt + 1))

        if response is None:
            raise RuntimeError("Gemini временно недоступен")

        answer = response.text or "Не удалось сформировать ответ."

        history.append({"role": "assistant", "content": answer})
        await message.answer(answer)

    except Exception:
        logging.exception("Ошибка Gemini API")

        if history and history[-1]["role"] == "user":
            history.pop()

        await message.answer(
            "Не удалось получить ответ. Gemini временно недоступен. "
            "Попробуй ещё раз позже."
        )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())