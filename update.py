import sqlite3
import telebot
from time import sleep

bot = telebot.TeleBot("7758603298:AAGJWi0x3fqEpRyBjdvy_eB4kAAdqMUKbjg")

conn = sqlite3.connect("bot.db")  # путь к БД
cursor = conn.cursor()

# Получаем все уникальные user_id
cursor.execute("SELECT DISTINCT user_id FROM activations")
user_ids = [row[0] for row in cursor.fetchall() if str(row[0]).isdigit()]

for user_id in user_ids:
    try:
        user = bot.get_chat(user_id)
        username = f"@{user.username}" if user.username else user.first_name or "Без имени"
        # Обновим все строки для этого user_id
        cursor.execute("UPDATE activations SET username = ? WHERE user_id = ?", (username, user_id))
        conn.commit()
        print(f"✅ Обновлено: {user_id} → {username}")
        sleep(0.5)  # не спамим Telegram API
    except Exception as e:
        print(f"⚠ Ошибка для {user_id}: {e}")

conn.close()
