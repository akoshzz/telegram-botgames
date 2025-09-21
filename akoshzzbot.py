import telebot
from telebot import types
import random

user_games = {}

bot = telebot.TeleBot(TOKEN)

# Список известных футболистов
footballers = {
    "Cristiano Ronaldo": "Криштиану Роналду — португальский футболист, многократный обладатель Золотого мяча и один из лучших игроков в истории футбола.",
    "Lionel Messi": "Лионель Месси — аргентинский футболист, многократный обладатель Золотого мяча и рекордсмен по количеству голов за Барселону и сборную Аргентины.",
    "Neymar": "Неймар — бразильский футболист, известный своими выдающимися навыками дриблинга и игрой в нападении.",
    "Kylian Mbappé": "Килиан Мбаппе — французский футболист, молодой талант, чемпион мира 2018 года, один из самых быстрых игроков в мире.",
    "Zlatan Ibrahimović": "Златан Ибрагимович — шведский футболист, известный своей яркой личностью, мощным ударом и мастерством игры на любом уровне.",
    "Mohamed Salah": "Мохамед Салах — египетский футболист, известный своей скоростью и уникальным стилем игры на фланге атаки.",
    "Robert Lewandowski": "Роберт Левандовский — польский нападающий, один из лучших бомбардиров мира, многократный чемпион Германии с Баварией.",
    "Virgil van Dijk": "Вирджил ван Дейк — голландский защитник, один из лучших центральных защитников в современном футболе."
}

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    btn1 = types.KeyboardButton("🎲 бросить кубик")
    btn2 = types.KeyboardButton("😊 поздороваться")
    btn3 = types.KeyboardButton("❓ показать помощь")
    btn4 = types.KeyboardButton("Угадай число!")
    btn5 = types.KeyboardButton("🎰 Рандом игра!")
    btn6 = types.KeyboardButton("Скажи анекдот!")
    btn7 = types.KeyboardButton("⚽ Известные футболисты")
    markup.add(btn1, btn2, btn3, btn4, btn5, btn6, btn7)
    bot.send_message(message.chat.id, "Hello! I am your first bot. \nChoose what to do", reply_markup=markup)

@bot.message_handler(func=lambda message: True)
def reply(message):
    print(f"Received message: {message.text}")

    if message.text == "🎲 бросить кубик":
        num = random.randint(1, 6)
        bot.send_message(message.chat.id, f"Ты выбросил: 🎲 {num}")
    
    elif message.text == "😊 поздороваться":
        bot.send_message(message.chat.id, "Привет! Рад тебя видеть!")
    
    elif message.text == "❓ показать помощь":
        bot.send_message(message.chat.id, "Я могу:\n - выбросить кубик 🎲\n - поздороваться 😊\n - показать все команды ❓\n - сыграть в игру 'Угадай число!'\n - сыграть в игру 'Рандом!'\n - расскажу анекдот!\n - расскажу о известных футболистах ⚽")
    
    elif message.text == "Угадай число!":
        user_games[message.chat.id] = random.randint(1, 5)
        bot.send_message(message.chat.id, "Я загадал число от 1 до 5. Попробуй угадать!")
    
    elif message.text == "🎰 Рандом игра!":
        user_games[message.chat.id] = random.randint(1, 10)
        bot.send_message(message.chat.id, "Я загадал число от 1 до 10. Попробуй угадать!")
    
    elif message.text == "Скажи анекдот!":
        joke = random.choice(jokes)
        bot.send_message(message.chat.id, joke)
    
    elif message.text == "⚽ Известные футболисты":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
        for footballer in footballers.keys():
            btn = types.KeyboardButton(footballer)
            markup.add(btn)
        bot.send_message(message.chat.id, "Выбери футболиста, чтобы узнать больше информации:", reply_markup=markup)
    
    elif message.chat.id in user_games:
        try:
            guess = int(message.text)
            if guess == user_games[message.chat.id]:
                bot.send_message(message.chat.id, "Поздравляю, ты угадал число!")
                del user_games[message.chat.id]
            else:
                bot.send_message(message.chat.id, "Не угадал, попробуй еще раз!")
        except ValueError:
            bot.send_message(message.chat.id, "Неправильный ввод! Напиши число от 1 до 10.")
    
    elif message.text in footballers:
        bot.send_message(message.chat.id, footballers[message.text])
    
    else:
        bot.send_message(message.chat.id, "Я не понимаю твоего ответа. Выбери команду из меню.")

try:
    bot.polling(none_stop=True, interval=1, timeout=20)
except Exception as e:
    print(f"Error: {e}")
