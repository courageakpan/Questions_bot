import os
import gspread
from google.oauth2.service_account import Credentials
from database import Session, Question
from dotenv import load_dotenv

load_dotenv()

SHEET_NAME = os.getenv('SHEET_NAME')
SERVICE_ACCOUNT_FILE = 'service_account.json'

def sync_sheets():
    scope = [
        'https://www.googleapis.com/auth/spreadsheets',
        'https://www.googleapis.com/auth/drive'
        ]
    creds = Credentials.from_service_account_file(
        SERVICE_ACCOUNT_FILE,
        scopes=scope
        )


    client = gspread.authorize(creds)
    sheet = client.open(SHEET_NAME).sheet1

    records = sheet.get_all_records()
    session = Session()
    for row in records:

        if 'question' not in row:
            continue

        question_text = row.get('question')

        if question_text is None:
            continue 

        question_text = str(question_text).strip()   

        if question_text == '':
            continue

        with session.no_autoflush:
            exist = session.query(Question).filter_by(text=question_text).first()

        if not exist:
            new_question = Question(text=question_text)
            session.add(new_question)    


    session.commit()
    session.close()

    print("Sync complete.")