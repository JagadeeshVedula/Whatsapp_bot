from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

# ── Keyword Rules ─────────────────────────────────────────────────────────────
# Add as many keyword → reply pairs as you want.
# Keywords are case-insensitive. First match wins.
KEYWORD_REPLIES = {
    "hello":    "👋 Hello! How can I help you today?",
    "hi":       "👋 Hi there! What can I do for you?",
    "price":    "💰 Please visit our website for pricing: https://example.com/pricing",
    "hours":    "🕐 We are open Mon–Sat, 9 AM to 6 PM IST.",
    "location": "📍 We are located at Hyderabad, Telangana, India.",
    "help":     "🆘 Available commands:\n• hi / hello\n• price\n• hours\n• location\n• contact",
    "contact":  "📞 Call us: +91-XXXXXXXXXX\n📧 Email: support@example.com",
}

DEFAULT_REPLY = (
    "🤖 Sorry, I didn't understand that.\n"
    "Type *help* to see what I can do!"
)
# ─────────────────────────────────────────────────────────────────────────────


def get_reply(incoming_msg: str) -> str:
    """Return the best matching reply for the incoming message."""
    msg = incoming_msg.strip().lower()
    for keyword, reply in KEYWORD_REPLIES.items():
        if keyword in msg:
            return reply
    return DEFAULT_REPLY


@app.route("/webhook", methods=["POST"])
def webhook():
    incoming_msg = request.form.get("Body", "")
    resp = MessagingResponse()
    resp.message(get_reply(incoming_msg))
    return str(resp)


@app.route("/", methods=["GET"])
def health():
    return "✅ WhatsApp Bot is running!", 200


if __name__ == "__main__":
    app.run(debug=True)
