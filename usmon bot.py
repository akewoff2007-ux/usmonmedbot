import telebot
from telebot import types

TOKEN = "8221510176:AAHNXCjzU7TRqyz4tIAXt31H5OMxBm8utBY"
bot = telebot.TeleBot(TOKEN)

ADMIN_ID = 6650887128

user_lang = {}
user_appointment = {}

texts = {
    "l": {
        "choose_lang": "Tilni tanlang / Choose your language:",
        "start": "Assalomu alaykum!\nUSMON MED KLINIKA rasmiy botiga xush kelibsiz 😊",
        "clinic_about": "🏥 USMON MED KLINIKA\n\nUSMON MED KLINIKA zamonaviy tibbiyot xizmatlarini taqdim etuvchi ishonchli maskan hisoblanadi. Bizning klinikamiz malakali shifokorlar, ilg‘or diagnostika uskunalari va bemorlar uchun qulay sharoit bilan ajralib turadi. Har bir bemorimizga individual yondashuvni ta’minlab, sifatli va xavfsiz davolash xizmatlarini ko‘rsatamiz. USMON MED KLINIKA – sog‘ligingizni ishonchli qo‘llarga topshirishingiz mumkin bo‘lgan joy.",
        "clinic_time": "⌚ *Klinika ish vaqti:*\n\nShifokorlar: 09:00 – 17:00\nInfeksionist: 15:00 – 18:00\nHamshiralar: 09:00 – 22:30",
        "location": "📍Manzil: Hazorasp tumani. Ibn Sino ko’chasi 8-uy\nMo’ljal: Tuman poliklinikasi ro’parasi",
        "contact": "📞 Aloqa: +998948596661",
        "services_text": "Xizmatlardan birini tanlang:",
        "back": "⬅ Orqaga",
        "appointment_text": "Qabulga yozilish uchun quyidagilarni kiriting:\n\nIsmingiz:\nTelefon raqamingiz:\nXizmat turi:\nSana:"
    },
    "k": {
        "choose_lang": "Тилни танланг / Choose your language:",
        "start": "Ассалому алайкум!\nУСМОН МЭД КЛИНИКА расмий ботига хуш келибсиз 😊",
        "clinic_about": "🏥 УСМОН МЭД КЛИНИКА\n\nУСМОН МЭД КЛИНИКА замонавий тиббиёт хизматларини тақдим этувчи ишончли маскан ҳисобланади. Бизнинг клиникамиз малакали шифокорлар, илғор диагностика ускуналари ва беморлар учун қулай шароит билан ажралиб туради. Ҳар бир беморимизга индивидуал ёндашувни таъминлаб, сифатли ва хавфсиз даволаш хизматларини кўрсатамиз. УСМОН МЭД КЛИНИКА – соғлигингизни ишончли қўлларга топширишингиз мумкин бўлган жой.",
        "clinic_time": "⌚ *Клиника иш вақти:*\n\nШифокорлар: 09:00 – 17:00\nИнфекционист: 15:00 – 18:00\nҲамширалар: 09:00 – 22:30",
        "location": "📍Манзилимиз: Хазарасп тумани. Ибн Сино кўчаси 8-уй\nМўлжал: Туман поликлиникаси рўпараси",
        "contact": "📞 Алоқа: +998948596661",
        "services_text": "Хизматлардан бирини танланг:",
        "back": "⬅ Орқага",
        "appointment_text": "Қабулга ёзиш учун қуйидагиларни киритинг:\n\nИсмингиз:\nТелефон рақамингиз:\nХизмат тури:\nСана:"
    }
}

doctors = [
    {"name_l": "Aminov Izatillo", "name_k": "Аминов Изатилло", "type": "INFEKSIONIST", "time": "15:00-18:00"},
    {"name_l": "Kurbonov Qadamboy", "name_k": "Курбонов Қадамбой", "type": "INFEKSIONIST", "time": "15:00-18:00"},
    {"name_l": "Qurbondurdiev G'ulomjon", "name_k": "Қурбондурдиев Г‘уломжон", "type": "UZI(ULTRA TOVUSHLI TESHKIRUV)", "time": "09:00-17:00"},
    {"name_l": "Davletova Manzura", "name_k": "Давлетова Манзура", "type": "MASSAJ,GIDROMASSAJ,FIZOTERAPIYA", "time": "09:00-17:00"},
    {"name_l": "Xajiev Rozmatjon", "name_k": "Хажиев Розматжон", "type": "LABARANT", "time": "09:00-17:00"},
    {"name_l": "Karimov Abdulhoshim", "name_k": "Каримов Абдулхошим", "type": "LABARANT(BUG'ALTER)", "time": "09:00-17:00"}
]

nurses = [
    {"name_l": "Avadullaeva Dilnoza", "name_k": "Авадуллаева Дилноза", "type": "KATTA HAMSHIRA"},
    {"name_l": "Egamberdieva Xosiyat", "name_k": "Егамбердиева Хосият", "type": "KATTA HAMSHIRA"}
]

services = [
    "INFEKSIONIST",
    "OZONATERAPIRA",
    "UZI(ULTRA TOVUSH)",
    "GIDROMASSAJ",
    "MASSAJ",
    "GINIKALOGIYA",
    "LABARATORIYA",
    "HAMSHIRALIK"
]

@bot.message_handler(commands=['start'])
def start(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("UZBEKCHA / Узбекча", "LOTINCHA / Latin")
    bot.send_message(message.chat.id, texts["l"]["choose_lang"], reply_markup=markup)

@bot.message_handler(func=lambda m: m.text in ["UZBEKCHA / Узбекча","LOTINCHA / Latin"])
def choose_lang(message):
    if message.text == "UZBEKCHA / Узбекча":
        user_lang[message.chat.id] = "k"
        lang = "k"
    else:
        user_lang[message.chat.id] = "l"
        lang = "l"
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.row("Klinika haqida","Klinika ish vaqti")
    markup.row("Manzil","Xizmatlar")
    markup.row("Shifokorlar","Qabulga yozilish")
    markup.row("Aloqa","Admin")
    bot.send_message(message.chat.id, texts[lang]["start"], reply_markup=markup)

@bot.message_handler(func=lambda m: m.text in ["Klinika haqida","Клиника ҳақида"])
def clinic_about(message):
    lang = user_lang.get(message.chat.id,"l")
    bot.send_message(message.chat.id, texts[lang]["clinic_about"])

@bot.message_handler(func=lambda m: m.text in ["Klinika ish vaqti","Клиника иш вақти"])
def clinic_time(message):
    lang = user_lang.get(message.chat.id,"l")
    bot.send_message(message.chat.id, texts[lang]["clinic_time"], parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text in ["Manzil","Манзил"])
def location(message):
    lang = user_lang.get(message.chat.id,"l")
    bot.send_message(message.chat.id, texts[lang]["location"])

@bot.message_handler(func=lambda m: m.text in ["Aloqa","Алоқа"])
def contact(message):
    lang = user_lang.get(message.chat.id,"l")
    bot.send_message(message.chat.id, texts[lang]["contact"])

@bot.message_handler(func=lambda m: m.text in ["Shifokorlar","Шифокорлар"])
def doctors_menu(message):
    lang = user_lang.get(message.chat.id,"l")
    text = ""
    for d in doctors:
        name = d["name_l"] if lang=="l" else d["name_k"]
        text += f"{name} - {d['type']} ({d['time']})\n"
    for n in nurses:
        name = n["name_l"] if lang=="l" else n["name_k"]
        text += f"{name} - {n['type']}\n"
    bot.send_message(message.chat.id, text)

@bot.message_handler(func=lambda m: m.text in ["Xizmatlar","Хизматлар"])
def services_menu(message):
    lang = user_lang.get(message.chat.id,"l")
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True)
    for s in services:
        markup.row(s)
    markup.row(texts[lang]["back"])
    bot.send_message(message.chat.id, texts[lang]["services_text"], reply_markup=markup)

@bot.message_handler(func=lambda m: m.text in ["Qabulga yozilish","Қабулга ёзиш"])
def appointment_start(message):
    user_lang.get(message.chat.id, "l")
    msg = bot.send_message(message.chat.id, "Ismingizni kiriting:")
    bot.register_next_step_handler(msg, get_name)

def get_name(message):
    user_appointment[message.chat.id] = {"name": message.text}
    msg = bot.send_message(message.chat.id, "Telefon raqamingizni kiriting:")
    bot.register_next_step_handler(msg, get_phone)

def get_phone(message):
    user_appointment[message.chat.id]["phone"] = message.text
    msg = bot.send_message(message.chat.id, "Xizmat turini kiriting:")
    bot.register_next_step_handler(msg, get_service)

def get_service(message):
    user_appointment[message.chat.id]["service"] = message.text
    msg = bot.send_message(message.chat.id, "Sana kiriting (DD/MM/YYYY):")
    bot.register_next_step_handler(msg, get_date)

def get_date(message):
    user_appointment[message.chat.id]["date"] = message.text
    data = user_appointment[message.chat.id]
    text = f"Yangi qabulga yozilish:\n\nIsm: {data['name']}\nTelefon: {data['phone']}\nXizmat: {data['service']}\nSana: {data['date']}"
    try:
        bot.send_message(ADMIN_ID, text)
        bot.send_message(message.chat.id, "Sizning arizangiz adminga yuborildi ✅")
    except Exception as e:
        bot.send_message(message.chat.id, f"Xato yuz berdi: {e}")

@bot.message_handler(func=lambda m: m.text in ["Admin","Админ"])
def admin_message(message):
    bot.send_message(message.chat.id, f"Siz admin. ID: {ADMIN_ID}")

bot.infinity_polling()

