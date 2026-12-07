import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import telebot

TOKEN = os.environ["BOT_TOKEN"]
bot = telebot.TeleBot(TOKEN)


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"ok")

    def log_message(self, *args):
        pass


def run_server():
    port = int(os.environ.get("PORT", 10000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()


threading.Thread(target=run_server, daemon=True).start()


@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(message, "नमस्ते! मैं आपका एनिमेशन बॉट हूँ।")


@bot.message_handler(func=lambda m: True)
def echo(message):
    bot.reply_to(message, "आपने लिखा: " + message.text)


bot.infinity_polling()
