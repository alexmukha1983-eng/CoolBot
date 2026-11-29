from dotenv import load_dotenv
import os
import telebot
import utils


load_dotenv()

my_tg_token = os.getenv("TOKEN")

bot = telebot.TeleBot(my_tg_token)
print("Бот Запущено!!!")


@bot.message_handler(commands=["start"])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "👋 Привіт! Я твій помічник!\n\n"
        "🤖 Ось список моїх можливостей:\n\n"
        "🪙 /coin — підкинути монетку\n"
        "🎲 /roll_dice — кинути кубик\n"
        "🔐 /password — згенерувати пароль\n"
        "🌟 /wish — побажання на день\n"
        "😂 /joke — розповісти жарт\n"
        "🧠 /fact — цікавий факт\n"
        "💬 /quote — мотиваційна цитата\n"
        "🔮 /future — передбачити майбутнє\n"
        "❤️ /compliment — отримати комплімент\n"
        "🎯 /challenge — челендж на день\n\n"
        "👇 Обирай команду та розважайся!"
    )


@bot.message_handler(commands=["coin"])
def coin_message(message):
    result = utils.flip_coin()
    bot.send_message(
        message.chat.id,
        f"Бот підкинув монетку. На ній випало — {result}"
    )


@bot.message_handler(commands=["roll_dice"])
def roll_diss(message):
    result = utils.roll_dice()
    bot.send_message(
        message.chat.id,
        f"Бот підкинув кубик. На ньому випало — {result}"
    )


@bot.message_handler(commands=["password"])
def password(message):
    result = utils.generate_password()
    bot.send_message(
        message.chat.id,
        f"Бот Придумує пароль. Він придумав такий пароль - {result}"
    )


@bot.message_handler(commands=["wish"])
def wish(message):
    result = utils.generate_wish()
    bot.send_message(
        message.chat.id,
        f"Ваше побажання на день - {result}"
    )


@bot.message_handler(commands=["joke"])
def joke(message):
    result = utils.generate_joke()
    bot.send_message(
        message.chat.id,
        f"Бот придумав такий жарт — {result}"
    )


@bot.message_handler(commands=["fact"])
def fact(message):
    result = utils.generate_fact()
    bot.send_message(
        message.chat.id,
        f"Бот згадав такий факт - {result}"
    )


@bot.message_handler(commands=["quote"])
def quote(message):
    result = utils.generate_quote()
    bot.send_message(
        message.chat.id,
        f"Бот підтримав тебе так - {result}"
    )


@bot.message_handler(commands=["future"])
def future(message):
    result = utils.predict_future()
    bot.send_message(
        message.chat.id,
        f"Бот попробував передбачити майбутнє — {result}"
    )


@bot.message_handler(commands=["compliment"])
def compliment(message):
    result = utils.generate_compliment()
    bot.send_message(
        message.chat.id,
        f"Бот зробив тобі комплімент — {result}"
    )


@bot.message_handler(commands=["challenge"])
def daily_challenge(message):
    result = utils.daily_challenge()
    bot.send_message(
        message.chat.id,
        f"Твій челендж на день це — {result}"
    )


bot.infinity_polling()
