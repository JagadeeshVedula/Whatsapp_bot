# WhatsApp Auto-Reply Bot 🤖

A keyword-based WhatsApp bot built with Python + Flask + Twilio, hosted on Railway.

---

## Project Structure

```
whatsapp-bot/
├── app.py            ← Main bot logic
├── requirements.txt  ← Python dependencies
├── Procfile          ← Railway/Render start command
└── README.md
```

---

## Setup Guide

### 1. Twilio Account (Free Sandbox)

1. Sign up at https://www.twilio.com (free)
2. Go to **Messaging → Try it out → Send a WhatsApp message**
3. You'll get a sandbox number (e.g. `+1 415 523 8886`)
4. From your WhatsApp, send the join code shown (e.g. `join bright-fox`) to that number
5. You're now connected to the sandbox ✅

---

### 2. Deploy to Railway (Free)

1. Push this project to a GitHub repo
2. Go to https://railway.app → **New Project → Deploy from GitHub**
3. Select your repo → Railway auto-detects Python + Procfile
4. After deploy, copy your public URL:
   `https://your-app-name.up.railway.app`

---

### 3. Configure Twilio Webhook

1. In Twilio Console → **Messaging → Settings → WhatsApp Sandbox Settings**
2. Set **"When a message comes in"** to:
   ```
   https://your-app-name.up.railway.app/webhook
   ```
3. Method: `HTTP POST`
4. Save ✅

---

### 4. Test It

Send any of these from WhatsApp to your Twilio sandbox number:

| Message   | Bot Reply                          |
|-----------|------------------------------------|
| `hi`      | Greeting message                   |
| `hello`   | Greeting message                   |
| `price`   | Pricing info / link                |
| `hours`   | Business hours                     |
| `location`| Your location                      |
| `contact` | Phone & email                      |
| `help`    | List of all commands               |
| *anything else* | Default "didn't understand" reply |

---

### 5. Add Your Own Keywords

Edit `app.py` → `KEYWORD_REPLIES` dict:

```python
KEYWORD_REPLIES = {
    "hello":    "👋 Hello!",
    "order":    "📦 Track your order at: https://...",   # ← add more like this
    "refund":   "💸 Email us at refund@example.com",
}
```

Redeploy → done!

---

## Go Live (Beyond Sandbox)

To use your own WhatsApp number (not sandbox):
- Apply for **Twilio WhatsApp Business API** approval
- Or use **Meta's Cloud API** (free, direct from Meta) at https://developers.facebook.com/docs/whatsapp

---

## Local Testing (Optional)

```bash
pip install -r requirements.txt
python app.py
# In another terminal:
ngrok http 5000
# Use the ngrok URL as your Twilio webhook
```
