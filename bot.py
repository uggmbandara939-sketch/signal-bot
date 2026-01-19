import telebot
import random
import time

#8487025740:AAHKdLJAa7xhaiVpbg1ps4iuGgolzA0Pdrc
TOKEN = '8487025740:AAHKdLJAa7xhaiVpbg1ps4iuGgolzA0Pdrc'
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def welcome(message):
    bot.reply_to(message, "සාදරයෙන් පිළිගන්නවා! \n\nසිග්නල් එකක් ලබා ගැනීමට /predict ලබාදෙන්න.")

@bot.message_handler(commands=['predict'])
def predict_signal(message):
    wait_msg = bot.send_message(message.chat.id, "🔄 දත්ත ගණනය කරමින් පවතිනවා...")
    time.sleep(2)
    
    # මෙතනට ඔබේ logic එක ඇතුළත් කළ හැකියි
    multiplier = round(random.uniform(1.20, 3.80), 2)
    accuracy = random.randint(82, 96)
    
    response = f"🚀 **NEXT SIGNAL** 🚀\n\n🎯 Multiplier: {multiplier}x\n✅ Accuracy: {accuracy}%\n\n⚠️ පරෙස්සමෙන් ක්‍රීඩා කරන්න!"
    bot.edit_message_text(response, message.chat.id, wait_msg.message_id, parse_mode='Markdown')

bot.polling()
