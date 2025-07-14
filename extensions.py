import telebot
import requests
import json
from config import TOKEN, slovar, keys

bot = telebot.TeleBot(TOKEN)
class Work:
    @staticmethod
    def get_price(message):
        values = message.text.split(" ")
        if len(values) == 3:
            quote, base, amount = values
            if quote not in slovar:
                bot.send_message(message.chat.id,f"Бот не распознал слово {quote}, проверьте корректность сообщения \n "
                                                  f"Чтобы посмотреть допустимые валюты испоьзуйте команду /values")

            if base not in slovar:
                bot.send_message(message.chat.id,f"Бот не распознал слово {base}, проверьте корректность сообщения \n "
                                                  f"Чтобы посмотреть допустимые валюты испоьзуйте команду /values")


            if int(amount) < 0:
                bot.send_message(message.chat.id,"Введите корректное количество валюты для перевода")

            try:
                r = requests.get(f"https://min-api.cryptocompare.com/data/price?fsym={keys[quote]}&tsyms={keys[base]}")
                text = json.loads(r.content)[keys[base]]
                bot.send_message(message.chat.id, f"Перевод {keys[quote]} в количестве {amount} будет равен {text*int(amount)}{keys[base]}")
                bot.send_message(message.chat.id, "Введите сообщение повторно")

            except KeyError:
                pass
        else:
            bot.send_message(message.chat.id, "Ваше сообщение должно содержать 3 слова \n" 
                                              "Пример: биткоин доллар 3")
            bot.send_message(message.chat.id, "Введите заново корректный запрос")

class APIException(Exception):
    pass
