 *Telegram Discussion Bot*

A production-ready automation bot that:

Syncs questions from Google Sheets

Stores them in a SQLite database

Automatically posts one discussion question to a Telegram group every 4 hours


 *Features*

Google Sheets integration (via Service Account)

SQLAlchemy database persistence

Scheduled posting with APScheduler

Telegram Bot API integration

Markdown formatted messages

Duplicate prevention

Rate-limit safe posting (1 question per cycle)

### Tech Stack

Python 3.12

Flask

SQLAlchemy

APScheduler

Requests

Google Sheets API

Telegram Bot API

### Project Structure
question_bot/
│
├── app.py                # Main Flask app & scheduler
├── database.py           # SQLAlchemy setup and models
├── sync_sheets.py        # Google Sheets synchronization
├── service_account.json  # Google service credentials
├── .env                  # Environment variables
└── questions.db          # SQLite database

⚙️ Setup Instructions
1️⃣ Clone Repository
git clone <your-repo-url>
cd question_bot

2️⃣ Create Virtual Environment
python -m venv .venv
source .venv/bin/activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Configure Environment Variables

Create a .env file:

BOT_TOKEN=your_telegram_bot_token
GROUP_CHAT_ID=-100xxxxxxxxxx
GROUP_LINK=https://t.me/your_group
SHEET_NAME=Your Google Sheet Name

5️⃣ Add Google Service Account

Create Google Cloud Project

Enable Google Sheets API

Create Service Account

Download credentials as service_account.json

Share your sheet with the service account email

6️⃣ Run the Application
python app.py

⏱ Scheduling

Google Sheets sync: every 1 minute

Telegram posting: every 4 hours

Posts only one unposted question per cycle

*Production Notes*

For deployment:

gunicorn app:app


Avoid using Flask’s built-in development server in production.

