import os
import requests
from flask import Flask
from dotenv import load_dotenv
from apscheduler.schedulers.background import BackgroundScheduler
from database import Session, Question
from sync_sheets import sync_sheets
from datetime import datetime, timezone

load_dotenv()

BOT_TOKEN = os.getenv('BOT_TOKEN')
GROUP_CHAT_ID = os.getenv('GROUP_CHAT_ID')
SHEET_NAME = os.getenv('SHEET_NAME')
GROUP_LINK = os.getenv('GROUP_LINK')

if not BOT_TOKEN or not GROUP_CHAT_ID or not SHEET_NAME or not GROUP_LINK:
    raise ValueError("Please set BOT_TOKEN, GROUP_CHAT_ID, SHEET_NAME, and GROUP_LINK in the .env file")


app = Flask(__name__)

def post_questions():
    session = Session()
    questions = session.query(Question)\
        .filter_by(posted=False)\
        .order_by(Question.id)\
        .first()
    
    if not questions:
        print("No new questions to post.")
        return

    message_text = f"""
    *DISCUSS*

    {questions.text}

    Join the discussion: {GROUP_LINK}
        """ 
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

    data = {
            "chat_id": GROUP_CHAT_ID,
            "text": message_text,
            "parse_mode": "Markdown"
        }
    response = requests.post(url, json=data)
    result = response.json()
    print(result)

    if result.get('ok'):
        questions.posted = True
        questions.posted_at = datetime.now(timezone.utc)
        session.commit()
        print("1 question posted successfully.")

    session.close()

    print("posting complete.")


scheduler = BackgroundScheduler()
scheduler.add_job(sync_sheets, 'interval', minutes=1)
scheduler.add_job(post_questions, 'interval', minutes=1)
scheduler.start()

@app.route('/')
def index():
    return "Question Bot is running!"

if __name__ == '__main__':
    app.run(port=5000, debug=False, use_reloader=False)