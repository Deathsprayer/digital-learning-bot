import telebot
import os

TOKEN = os.getenv("8986261566:AAGinNYTo3zVXgre56C5vEmLly4Gf3B-_hc")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    text = """
Welcome to Digital Learning Hub!

Choose what you want:

📚 /ebooks - E-books
🎓 /courses - Courses & Tutorials
🤝 /affiliate - Affiliate Offers
🎨 /templates - Graphic Design Templates
🎞️ /presets - Presets & Editing Resources
📝 /study - Study Materials
💻 /software - Software & Scripts
🛠️ /services - Services
"""
    bot.reply_to(message, text)

@bot.message_handler(commands=['ebooks'])
def ebooks(message):
    bot.reply_to(message, "Send your e-book links or PDF delivery instructions here.")

@bot.message_handler(commands=['courses'])
def courses(message):
    bot.reply_to(message, "List your courses and tutorials here.")

@bot.message_handler(commands=['affiliate'])
def affiliate(message):
    bot.reply_to(message, "Add your affiliate links here.")

@bot.message_handler(commands=['templates'])
def templates(message):
    bot.reply_to(message, "Share your graphic design templates here.")

@bot.message_handler(commands=['presets'])
def presets(message):
    bot.reply_to(message, "Share your presets and editing resources here.")

@bot.message_handler(commands=['study'])
def study(message):
    bot.reply_to(message, "Provide your study materials here.")

@bot.message_handler(commands=['software'])
def software(message):
    bot.reply_to(message, "Provide software or script download details here.")

@bot.message_handler(commands=['services'])
def services(message):
    bot.reply_to(message, "List the services you offer and how customers can contact you.")

print("Bot is running...")
bot.infinity_polling()