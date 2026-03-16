import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton
import time
import random
import threading

# ================= কনফিগারেশন =================
BOT_TOKEN = '8620762862:AAESIXZOh7Hi8pRNezOnzdeoxre8ejIfOIo'
CHANNEL_ID = '@aviator_signal3467' 
BUTTON_LINK = 'https://1wezue.com/casino' 
PROMO_CODE = 'BLACK110' 
# ===============================================

bot = telebot.TeleBot(BOT_TOKEN)

# গ্লোবাল ভেরিয়েবল 
is_running = False
active_image_id = None

# ================= বাটন ডিজাইন =================
def get_colored_inline_button(url=BUTTON_LINK, text="🟢 Play Here 🟢"):
    # ইমোজি ব্যবহার করে বাটন কালারফুল ও আকর্ষণীয় করা হয়েছে
    markup = InlineKeyboardMarkup()
    btn = InlineKeyboardButton(text, url=url)
    markup.add(btn)
    return markup

# ================= মেইন মেনু প্যানেল =================
def main_menu():
    markup = InlineKeyboardMarkup(row_width=1)
    btn_auto = InlineKeyboardButton("🤖 অটো সিগন্যাল (Loop)", callback_data="menu_auto")
    btn_manual = InlineKeyboardButton("🎯 ম্যানুয়াল সিগন্যাল", callback_data="menu_manual")
    btn_custom = InlineKeyboardButton("📝 কাস্টম পোস্ট তৈরি", callback_data="menu_custom")
    btn_stop = InlineKeyboardButton("🛑 অটো সিগন্যাল বন্ধ করুন", callback_data="menu_stop")
    markup.add(btn_auto, btn_manual, btn_custom, btn_stop)
    return markup

@bot.message_handler(commands=['start', 'menu'])
def send_menu(message):
    bot.send_message(message.chat.id, "👑 **অ্যাডমিন কন্ট্রোল প্যানেল** 👑\n\nনিচের মেনু থেকে আপনার পছন্দমতো অপশন বেছে নিন:", reply_markup=main_menu(), parse_mode='Markdown')

# ================= অটো সিগন্যাল লজিক =================
def auto_signal_loop():
    global is_running, active_image_id
    while is_running:
        try:
            if not active_image_id:
                time.sleep(2)
                continue

            multiplier = f"{random.uniform(1.20, 3.50):.2f}"
            caption_text = f"🎯 <b>Entry Confirmed</b> 🎯\n\n🌐 Site: 👉 <a href='{BUTTON_LINK}'>Click Here To Play</a> 👈\n🚪 Exit at: <b>{multiplier}x</b>\n\nUSE PROMO: <b>{PROMO_CODE}</b> and get 500% Bonus"
            
            sent_msg = bot.send_photo(CHANNEL_ID, photo=active_image_id, caption=caption_text, parse_mode='HTML', reply_markup=get_colored_inline_button())
            time.sleep(20)
            
            result = random.choices(['WIN', 'LOSS'], weights=[80, 20])[0]
            if result == 'WIN':
                bot.send_message(CHANNEL_ID, "✅ <b>WIN</b> 💸", parse_mode='HTML', reply_to_message_id=sent_msg.message_id)
                bot.send_message(CHANNEL_ID, "🤑")
            else:
                bot.send_message(CHANNEL_ID, "❌ <b>LOSS</b> 💔", parse_mode='HTML', reply_to_message_id=sent_msg.message_id)
            
            checking_msg = bot.send_message(CHANNEL_ID, "⏳ <b>Checking new signal...</b> 👁", parse_mode='HTML')
            time.sleep(5)
            try: bot.delete_message(CHANNEL_ID, checking_msg.message_id)
            except: pass
        except Exception as e:
            time.sleep(5)

# ================= সিঙ্গেল সিগন্যাল লজিক =================
def send_single_signal(photo_id, multiplier):
    try:
        caption_text = f"🎯 <b>Entry Confirmed</b> 🎯\n\n🌐 Site: 👉 <a href='{BUTTON_LINK}'>Click Here To Play</a> 👈\n🚪 Exit at: <b>{multiplier}x</b>\n\nUSE PROMO: <b>{PROMO_CODE}</b> and get 500% Bonus"
        sent_msg = bot.send_photo(CHANNEL_ID, photo=photo_id, caption=caption_text, parse_mode='HTML', reply_markup=get_colored_inline_button())
        time.sleep(20)
        
        result = random.choices(['WIN', 'LOSS'], weights=[80, 20])[0]
        if result == 'WIN':
            bot.send_message(CHANNEL_ID, "✅ <b>WIN</b> 💸", parse_mode='HTML', reply_to_message_id=sent_msg.message_id)
            bot.send_message(CHANNEL_ID, "🤑")
        else:
            bot.send_message(CHANNEL_ID, "❌ <b>LOSS</b> 💔", parse_mode='HTML', reply_to_message_id=sent_msg.message_id)
    except Exception as e:
        print(e)

# ================= বাটন কলব্যাক হ্যান্ডলার =================
@bot.callback_query_handler(func=lambda call: True)
def handle_query(call):
    global is_running
    chat_id = call.message.chat.id
    
    if call.data == "menu_auto":
        msg = bot.send_message(chat_id, "🤖 **অটো সিগন্যাল শুরু করতে:**\nদয়া করে সিগন্যালের জন্য একটি ছবি পাঠান।")
        bot.register_next_step_handler(msg, process_auto_photo)
        
    elif call.data == "menu_stop":
        is_running = False
        bot.send_message(chat_id, "🛑 **অটো সিগন্যাল লুপ বন্ধ করা হয়েছে।**", reply_markup=main_menu())
        
    elif call.data == "menu_manual":
        msg = bot.send_message(chat_id, "🎯 **ম্যানুয়াল সিগন্যাল:**\nছবির ক্যাপশনে আপনার কাঙ্খিত মাল্টিপ্লায়ার (যেমন: 2.50) লিখে একটি ছবি পাঠান।")
        bot.register_next_step_handler(msg, process_manual_photo)
        
    elif call.data == "menu_custom":
        msg = bot.send_message(chat_id, "📝 **কাস্টম পোস্ট:**\nআপনি চ্যানেলে যা পোস্ট করতে চান (যেকোনো লেখা বা ছবি) তা এখানে পাঠান।")
        bot.register_next_step_handler(msg, process_custom_post_step1)

# ================= নেক্সট স্টেপ হ্যান্ডলারস =================
def process_auto_photo(message):
    global active_image_id, is_running
    if not message.photo:
        bot.send_message(message.chat.id, "❌ আপনি ছবি পাঠাননি। আবার মেনু থেকে চেষ্টা করুন।", reply_markup=main_menu())
        return
    active_image_id = message.photo[-1].file_id
    if not is_running:
        is_running = True
        threading.Thread(target=auto_signal_loop, daemon=True).start()
        bot.send_message(message.chat.id, "✅ **অটো সিগন্যাল শুরু হয়েছে!**", parse_mode='Markdown', reply_markup=main_menu())
    else:
        bot.send_message(message.chat.id, "✅ **নতুন ছবি আপডেট হয়েছে!**", reply_markup=main_menu())

def process_manual_photo(message):
    if not message.photo:
        bot.send_message(message.chat.id, "❌ আপনি ছবি পাঠাননি। আবার চেষ্টা করুন।", reply_markup=main_menu())
        return
    photo_id = message.photo[-1].file_id
    multiplier = message.caption if message.caption else f"{random.uniform(1.50, 3.00):.2f}"
    
    # সিঙ্গেল সিগন্যাল ব্যাকগ্রাউন্ডে পাঠানো হবে
    threading.Thread(target=send_single_signal, args=(photo_id, multiplier), daemon=True).start()
    bot.send_message(message.chat.id, f"✅ **ম্যানুয়াল সিগন্যাল ({multiplier}x) পাঠানো হয়েছে!**", parse_mode='Markdown', reply_markup=main_menu())

# কাস্টম পোস্ট তৈরির ধাপসমূহ
custom_data = {}

def process_custom_post_step1(message):
    chat_id = message.chat.id
    custom_data[chat_id] = {'message': message}
    
    msg = bot.send_message(chat_id, "🔗 **এবার বাটন সেট করুন:**\n\nবাটনের নাম এবং লিংক নিচের মতো করে পাঠান:\n`🔵 My Custom Button - https://mylink.com`\n\n(বাটন না চাইলে `skip` লিখুন)", parse_mode='Markdown')
    bot.register_next_step_handler(msg, process_custom_post_step2)

def process_custom_post_step2(message):
    chat_id = message.chat.id
    user_msg = custom_data[chat_id]['message']
    
    markup = InlineKeyboardMarkup()
    if message.text.lower() != 'skip':
        try:
            # "Button Name - Link" ফরম্যাট থেকে আলাদা করা
            btn_text, btn_link = message.text.split(' - ')
            markup.add(InlineKeyboardButton(btn_text.strip(), url=btn_link.strip()))
        except:
            bot.send_message(chat_id, "❌ বাটনের ফরম্যাট ভুল হয়েছে। পোস্টটি বাটন ছাড়াই পাঠানো হচ্ছে।")
            
    # চ্যানেলে কাস্টম পোস্ট সেন্ড করা
    try:
        if user_msg.photo:
            bot.send_photo(CHANNEL_ID, photo=user_msg.photo[-1].file_id, caption=user_msg.caption, parse_mode='HTML', reply_markup=markup)
        else:
            bot.send_message(CHANNEL_ID, text=user_msg.text, parse_mode='HTML', reply_markup=markup)
        bot.send_message(chat_id, "✅ **কাস্টম পোস্ট চ্যানেলে সফলভাবে পাঠানো হয়েছে!**", parse_mode='Markdown', reply_markup=main_menu())
    except Exception as e:
        bot.send_message(chat_id, f"❌ এরর: {e}")

# বট রান করা
if __name__ == '__main__':
    print("🚀 মেনু-বট চালু হয়েছে! টেলিগ্রামে গিয়ে /start লিখুন।")
    bot.polling(none_stop=True)