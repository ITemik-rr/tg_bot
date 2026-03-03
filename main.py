import telebot
from config import TOKEN
from bot_logic import gen_facts, send_pass, rand_coin

import config
print(config.TOKEN)



bot = telebot.TeleBot(TOKEN)


# Обработка команд '/start' и '/help'
@bot.message_handler(commands=['help', 'start'])
def send_welcome(message):
    bot.reply_to(message, "Привет, я EchoBot. /info для подробностей")



@bot.message_handler(commands = ["fact"])
def send_fact(message):
    bot.reply_to(message, gen_facts())

@bot.message_handler(commands = ["pass"])
def gen_pass(message):
   bot.reply_to(message, send_pass(10))  

@bot.message_handler(commands = ['coin'])
def pr_coin(message):
    coin = rand_coin()
    bot.reply_to(message, f"Монетка выпала так: {coin}")

@bot.message_handler(commands=['info'])
def send_info(message):
    bot.reply_to(message, "/start-приветствие, /fact- рассказывает факты, /pass - генератор паролей, /coin - подброс монетки")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    # Отправляем пользователю сообщение в ответ
    bot.reply_to(message, "Спасибо, фото получено!")

# Класс автомобиля
class Car:
    def __init__(self, color, brand):
        self.color = color
        self.brand = brand

    def info(self):
        return f"🚗 {self.color} {self.brand}"

# Хэндлер для команды /car
@bot.message_handler(commands=['car'])
def handle_car(message):
    # Берём весь текст сообщения
    text = message.text

    # Убираем команду /car и пробелы в начале и конце
    args = text.replace('/car', '').strip()

    # Проверяем, что пользователь ввёл данные
    if not args:
        bot.reply_to(message, "Напишите: /car цвет марка\nПример: /car красный BMW")
        return

    # Разделяем текст на две части: цвет и марка (по первому пробелу)
    parts = args.split(' ', 1)  # 1 означает: разделить только по первому пробелу

    # Проверяем, что ввели и цвет, и марку
    if len(parts) != 2:
        bot.reply_to(message, "Укажите и цвет, и марку. Пример: /car синий Toyota")
        return

    color, brand = parts[0], parts[1]

    # Создаём экземпляр класса Car
    my_car = Car(color, brand)

    # Получаем информацию о машине
    car_info = my_car.info()

    # Отправляем результат в чат
    bot.reply_to(message, car_info)
bot.infinity_polling()
