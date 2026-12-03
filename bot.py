import logging
import os

import telebot
from telebot import types


BOT_TOKEN = os.environ.get("BOT_TOKEN")

if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN is not set. Set it before starting the bot.")


BUSINESS_NAME = os.environ.get("BUSINESS_NAME", "CROWN ORGANIZARION")
BUSINESS_HOURS = os.environ.get(
    "BUSINESS_HOURS",
    "Monday-Friday: 6:00 AM-9:00 AM and 6:00 PM-9:00 PM\n\n"
    "Saturday-Sunday: 6:00 AM-9:00 PM",
)
BUSINESS_ADDRESS = os.environ.get(
    "BUSINESS_ADDRESS", "Bharatpur-7, Bishal chowk, Chitwan, Nepal"
)
BUSINESS_PHONE = os.environ.get("BUSINESS_PHONE", "9847231765")
BUSINESS_SERVICES = os.environ.get(
    "BUSINESS_SERVICES", "1) Web Development\n2) Telegram Chat bot \n3) Virtual Assistant\n4) Data Analysis \n5) Data Entry \n6) Data Mining and Cleaning  "
)

logging.basicConfig(level=logging.INFO)
bot = telebot.TeleBot(BOT_TOKEN)


def main_menu():
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.row("Services", "Opening hours")
    keyboard.row("Location", "Contact us")
    return keyboard


def welcome_message():
    return (
        f"Hello, welcome to {BUSINESS_NAME}!\n\n"
        "How may we help you today? Choose an option below."
    )


@bot.message_handler(commands=["start", "hello", "hi", "krishal"])
def send_welcome(message):
    bot.reply_to(message, welcome_message(), reply_markup=main_menu())


@bot.message_handler(
    func=lambda message: message.text
    and message.text.strip().lower() in {"start", "hello", "hi", "krishal"}
)
def send_welcome_text(message):
    bot.reply_to(message, welcome_message(), reply_markup=main_menu())


@bot.message_handler(
    func=lambda message: message.text
    and message.text.strip().lower() in {"services", "what do you offer"}
)
def send_services(message):
    bot.reply_to(message, f"Our services:\n{BUSINESS_SERVICES}", reply_markup=main_menu())


@bot.message_handler(
    func=lambda message: message.text
    and message.text.strip().lower() in {"opening hours", "hours", "when are you open"}
)
def send_hours(message):
    bot.reply_to(message, f"Our opening hours are {BUSINESS_HOURS}.", reply_markup=main_menu())


@bot.message_handler(
    func=lambda message: message.text
    and message.text.strip().lower() in {"location", "address", "where are you"}
)
def send_location(message):
    bot.reply_to(message, f"You can find us at: {BUSINESS_ADDRESS}", reply_markup=main_menu())


@bot.message_handler(
    func=lambda message: message.text
    and message.text.strip().lower() in {"contact us", "contact", "phone"}
)
def send_contact(message):
    bot.reply_to(message, f"You can contact us at {BUSINESS_PHONE}.", reply_markup=main_menu())


@bot.message_handler(func=lambda message: True)
def handle_unknown_message(message):
    bot.reply_to(
        message,
        "Thanks for your message. Please choose an option below, or leave your name and request and we will get back to you.",
        reply_markup=main_menu(),
    )


if __name__ == "__main__":
    logging.info("Starting %s Telegram bot", BUSINESS_NAME)
    bot.infinity_polling(skip_pending=True)


