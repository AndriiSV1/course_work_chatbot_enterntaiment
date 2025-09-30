import random
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "TOKEN"

MOVIES_BY_GENRE = {
    "комедія": ["Назад у майбутнє", "Groundhog Day", "The Grand Budapest Hotel"],
    "драма": ["Shawshank Redemption", "Forrest Gump", "The Godfather"],
    "фантастика": ["Interstellar", "Inception", "The Matrix"],
    "анімація": ["Toy Story", "Spirited Away", "Coco"]
}

MUSIC_BY_GENRE = {
    "поп": ["Dua Lipa - Levitating", "Taylor Swift - Shake It Off", "The Weeknd - Blinding Lights"],
    "рок": ["Queen - Bohemian Rhapsody", "Nirvana - Smells Like Teen Spirit", "Muse - Starlight"],
    "класика": ["Beethoven - Moonlight Sonata", "Mozart - Eine kleine Nachtmusik"]
}

GAMES_BY_GENRE = {
    "екшн": ["Doom", "God of War"],
    "стратегія": ["Civilization VI", "StarCraft II"],
    "інді": ["Hades", "Stardew Valley"]
}

SHORT_STORIES = [
    "882 р. – об'єднання земель Олегом",
    "988 р. – прийняття християнства за Володимира Великого",
    "1019-1054 рр. – правління Ярослава Мудрого та створення першого кодексу законів",
    "1187 р. – перша згадка назви Україна",
    "1648 р. – початок Національно-визвольної війни на чолі з Богданом Хмельницьким",
    "1917 р. – проголошення УНР, 1991 р. – відновлення незалежності України",
    "1996 р. – прийняття Конституції та запровадження гривні",
    "2004 р. – Помаранчева революція",
    " 2013-2014 рр. – Революція Гідності та початок російської агресії."
]

# === ІНІЦІАЛІЗАЦІЯ БОТА ===
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ---Keyboards---
menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎬 Фільми"), KeyboardButton(text="🎬 Музика")],
        [KeyboardButton(text="😂 Жарт"), KeyboardButton(text="📖 Історія")],
        [KeyboardButton(text="🎮 Ігри")],
        [KeyboardButton(text="ℹ️ Допомога")],
    ],
    resize_keyboard=True

)

games_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🔢 Вгадай число"), KeyboardButton(text="✂️ Камінь-ножиці-папір")],
        [KeyboardButton(text="⬅️ Назад")],
    ],
    resize_keyboard=True
)
# ---In line keyboards---
recommendations_menu = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Комедія", callback_data="genre_комедія")],
        [InlineKeyboardButton(text="Драма", callback_data="genre_драма")],
        [InlineKeyboardButton(text="Фантастика", callback_data="genre_фантастика")],
        [InlineKeyboardButton(text="Анімація", callback_data="genre_анімація")]
    ]
)

recommendations_music = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Поп", callback_data="music_поп")],
        [InlineKeyboardButton(text="Рок", callback_data="music_рок")],
        [InlineKeyboardButton(text="Класика", callback_data="music_класика")]
    ]
)
# ---Processors---
@dp.message()
async def main_handler(message: types.Message):
    text = message.text.lower()

    if text in ("/start", "меню", "привіт"):
        await message.answer("Вітаю! Я розважальний бот 😎\nОбери опцію:", reply_markup=menu)

    elif "фільми" in text:
        await message.answer("Доступні жанри (фільми):", reply_markup=recommendations_menu)

    elif "музика" in text:
        await message.answer("Доступна музика у жанрі:", reply_markup=recommendations_music)

    elif "жарт" in text:
        jokes = [
            "— Чому програмісти не люблять природу? Бо там багато багів.",
            "— Як програміст рахує овечок? While(sheep < n)...",
            "Скажіть, це ваш автомобіль? — Частково. — Це як? — Ну, він оформлений на дружину,\n"
            " їздить на ньому син, іноді дочка, а ремонт — мій",
            "Тату, наша вчителька просила, щоб ти більше не допомагав мені з домашніми завданнями,\n"
            " — бо й так помилок вистачає! ",
            "Чому на глобусі стільки пилюки? — питає вчитель Наталочку. \n"
            "— Бо ви потрапили пальцем якраз на Сахару, — відповідає дівчинка."
        ]
        await message.answer("😂 " + random.choice(jokes))

    elif "історія" in text:
        await message.answer("📖 " + random.choice(SHORT_STORIES))

    elif "ігри" in text:
        await message.answer("🎮 Обери гру:", reply_markup=games_menu)

    elif "вгадай число" in text:
        secret = random.randint(1, 50)
        await message.answer(f"🔢 Я загадав число від 1 до 50. Спробуй вгадати!")
        dp.secret_number = secret  # зберігаємо в Dispatcher

    elif text.isdigit() and hasattr(dp, "secret_number"):
        guess = int(text)
        if guess == dp.secret_number:
            await message.answer("🎉 Вітаю, ти вгадав! Повертаємось у меню.", reply_markup=menu)
            del dp.secret_number
        elif guess < dp.secret_number:
            await message.answer("🔻 Мною загадане число більше! Спробуй ще.")
        else:
            await message.answer("🔺 Мною загадане число менше! Спробуй ще.")

    elif "камінь" in text or "ножиці" in text or "папір" in text:
        options = ["камінь", "ножиці", "папір"]
        comp = random.choice(options)
        await message.answer(f"Я обираю: {comp}")
        if text == comp:
            await message.answer("Нічия! 😐")
        elif (text == "камінь" and comp == "ножиці") or \
             (text == "ножиці" and comp == "папір") or \
             (text == "папір" and comp == "камінь"):
            await message.answer("Ти виграв! 🎉")
        else:
            await message.answer("Я виграв! 😎")

    elif "допомога" in text:
        await message.answer("ℹ️ Я можу:\n- рекомендувати фільми, музику, ігри\n- розказати жарт\n- поділитися історією\n- зіграти з тобою в ігри")

    elif "назад" in text:
        await message.answer("Повертаємось у меню:", reply_markup=menu)

    else:
        await message.answer("Не розумію 🤔 Обери опцію в меню.", reply_markup=menu)

@dp.callback_query()
async def callbacks_handler(callback: types.CallbackQuery):
    data = callback.data

    if data.startswith("genre_"):
        genre = data.split("_")[1]
        recs = "\n".join(MOVIES_BY_GENRE[genre])
        await callback.message.answer(
            f"🎬 Фільми у жанрі *{genre}*:\n{recs}",
            parse_mode="Markdown"
        )
        await callback.answer()

    elif data.startswith("music_"):
        genre = data.split("_")[1]
        recs = "\n".join(MUSIC_BY_GENRE[genre])
        await callback.message.answer(
            f"🎵 Музика у жанрі *{genre}*:\n{recs}",
            parse_mode="Markdown"
        )
        await callback.answer()


#---Start---
async def main():
    print("🤖 Бот запущений!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
