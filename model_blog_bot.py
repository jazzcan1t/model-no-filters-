import requests
from telegram import Bot
import openai
import schedule
import time
import random
import os

# === НАСТРОЙКИ ===
TG_TOKEN = "ТОКЕН_БОТА"       # токен от BotFather
CHANNEL_ID = "@имя_канала"    # канал или чат
OPENAI_KEY = "КЛЮЧ_OPENAI"    # https://platform.openai.com/

bot = Bot(token=TG_TOKEN)
openai.api_key = OPENAI_KEY

# Варианты тем для постов
TOPICS = [
    "утро девушки-модели",
    "история о фотосессии",
    "путешествие и эмоции",
    "любимый кофе или еда",
    "фитнес и уход за собой",
    "романтичное настроение",
    "общение с подписчиками",
]

def generate_story():
    topic = random.choice(TOPICS)
    prompt = f"""
    Ты — девушка-фотомодель, которая ведет личный блог в Telegram.
    Напиши пост на тему: {topic}.
    Стиль: живой, лёгкий, дружелюбный, с лёгким флиртом.
    Объем: 4–6 предложений.
    Добавь смайлики, чтобы текст выглядел как пост в Instagram.
    """
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",  # можно заменить на "gpt-4o-mini"
        messages=[
            {"role": "system", "content": "Ты ведешь блог от лица девушки-фотомодели."},
            {"role": "user", "content": prompt}
        ],
        max_tokens=300
    )
    return response.choices[0].message["content"].strip()

def generate_image():
    styles = [
        "фотография девушки-модели в стиле Instagram, модный образ, естественный свет",
        "lifestyle фото девушки, стильный наряд, атмосфера города",
        "модель в кафе с чашкой кофе, стиль Instagram, мягкий свет",
        "девушка в спортивной одежде в зале или на пробежке, динамика",
        "портрет девушки-модели с лёгкой улыбкой, профессиональная фотография",
    ]
    prompt = random.choice(styles)

    response = openai.images.generate(
        model="gpt-image-1",
        prompt=prompt,
        size="1024x1024"
    )
    return response.data[0].url

def publish_post():
    story = generate_story()
    image_url = generate_image()

    bot.send_photo(chat_id=CHANNEL_ID, photo=image_url, caption=story)
    print("✅ Опубликован новый пост")

    # Следующая публикация через 6–12 часов
    delay = random.randint(21600, 43200)
    schedule.clear()
    schedule.every(delay).seconds.do(publish_post)

# === СТАРТ ===
publish_post()

print("🤖 Блог-модель запущен: посты каждые 6–12 часов")

while True:
    schedule.run_pending()
    time.sleep(10)
