import telebot
from extensions import Work
from config import TOKEN, keys

bot = telebot.TeleBot(TOKEN)


@bot.message_handler(commands=["start", "help"])
def echo_test(messege: telebot.types.Message):
    text = ("Конвектор требует от вас запись следующего вида:"
            " 'валюта из которой вы хотите перевести' 'валюта в которую вы хотите перевести'"
            " 'количество валюты, которое у вас есть(дробные числа вводить через точку)'\n "
            "Пример: биткоин доллар 3 \n"
            "чтобы увидеть список доступных валют введите команду /values")
    bot.reply_to(messege, text)

@bot.message_handler(commands=["values"])
def echo_test(message: telebot.types.Message):
    text = "Доступные валюты"
    for key in keys.keys():
        text = "\n".join((text, key,))
    bot.reply_to(message, text)



@bot.message_handler(content_types=["text"])
def echo_test(message: telebot.types.Message):
    Work.get_price(message)

bot.polling(none_stop=True)