import time
import psutil
import telebot
from config import token
bot = telebot.TeleBot(token)


@bot.message_handler(commands=['start'])
def send_welcome(message):
    bot.reply_to(message, """\
Привет, я бот, который показывает загрузку твоего компьютера и количество места на диске с оставшейся паметью\
""")


@bot.message_handler(commands=['help'])
def send_welcome(message):
    bot.reply_to(message, """\
Команды бота:
/start - Запускает бота и выводит приветственное сообщение
/help - Выводит информацию о боте
/report - Запускает проверку компьютера\
""")  


@bot.message_handler(commands=['report'])
def report(message):
    print("Количество логических процессоров:", psutil.cpu_count())
    print("Количество физических процессоров:", psutil.cpu_count(logical=False))
    print(f"Загрузка процессора: {psutil.cpu_percent(interval=1)}%")
    ram = psutil.virtual_memory()
    print("Занято ОЗУ:", f"{(ram.total - ram.available) / (1024 ** 3):.2f} ГиБ из {ram.total / (1024 ** 3):.2f} ГиБ")
    disk = psutil.disk_usage("/")
    print(f"Объём диска: {disk.total / (1000**3):.2f} ГБ")
    print(f"Использовано: {disk.used / (1000**3):.2f} ГБ")
    print(f"Свободно: {disk.free / (1000**3):.2f} ГБ")


if __name__ == "__main__":
    try:
        report()
    except:
        print("поризошла ошибка при выполнении отчёта")