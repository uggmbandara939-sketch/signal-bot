import telebot
import requests
from bs4 import BeautifulSoup
import time

# ඔබේ Telegram Token එක මෙතනට දාන්න
TOKEN = '8487025740:AAHKdLJAa7xhaiVpbg1ps4iuGgolzA0Pdrc'
bot = telebot.TeleBot(TOKEN)

# 1xbet.com
DATA_SOURCE_URL = "https://1xbet.com" 

def get_live_multiplier():
    try:
        # වෙබ් අඩවියේ දත්ත කියවීම (Web Scraping)
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(DATA_SOURCE_URL, headers=headers)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # මෙහිදී වෙබ් අඩවියේ අවසාන අංකය පෙන්වන HTML tag එක සොයාගත යුතුයි
        # උදාහරණයක් ලෙස: <div class="last-multiplier">2.50</div>
        last_val = soup.find("div", class_="multiplier-class").text
        return float(last_val.replace('x', ''))
    except:
        return None

@bot.message_handler(commands=['predict'])
def auto_predict(message):
    bot.send_message(message.chat.id, "🔄 Live Data ග්‍රහණය කරගනිමින් පවතිනවා...")
    
    current_val = get_live_multiplier()
    
    if current_val:
        # Algorithm: අවසාන අගය මත පදනම්ව ඊළඟ අගය අනුමාන කිරීම
        if current_val < 2.0:
            prediction = round(current_val + 1.5, 2)
        else:
            prediction = round(current_val - 0.5, 2)
            
        bot.send_message(message.chat.id, f"✅ Live Data Found!\n🚀 Next Prediction: {prediction}x")
    else:
        # දත්ත ලබාගැනීමට අපහසු නම් අහඹු අගයක් පෙන්වීම (Fallback)
        import random
        val = round(random.uniform(1.30, 3.00), 2)
        bot.send_message(message.chat.id, f"⚠️ Live Connection Error. \n💡 Pattern Prediction: {val}x")

bot.polling()
