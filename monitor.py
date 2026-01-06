#from dotenv import load_dotenv
#load_dotenv()
import requests
from bs4 import BeautifulSoup
import os

# Configuration
URL = "https://www.ugc.gov.in/incorp"
TELEGRAM_TOKEN = os.getenv("8327462894:AAH4KePMvR4I-bDE6Rsmk3_EftAY_i7nqVY")
CHAT_ID = os.getenv("1351800402")
DATA_FILE = "last_notice.txt"

def send_telegram(message):
    api_url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(api_url, data={"chat_id": CHAT_ID, "text": message, "parse_mode": "HTML"})

def monitor():
    try:
        HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}
        response = requests.get(URL, headers=HEADERS, timeout=15)
        #response = requests.get(URL, timeout=15)
        soup = BeautifulSoup(response.text, 'html.parser')
                      
        # Target the specific notice area (adjusting for typical UGC site structure)
        # We look for the main content container or specific table rows
        content_area = soup.find('div', {'id': 'ContentPlaceHolder1_div_Notice'}) or soup.find('table')
        current_text = content_area.get_text(strip=True) if content_area else ""

        # Load last known state
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                last_text = f.read()
        else:
            last_text = ""

        # Compare and Notify
        if current_text and current_text != last_text:
            send_telegram(f"🔔 <b>UGC Update Detected!</b>\nNew content found at: {URL}")
            with open(DATA_FILE, "w") as f:
                f.write(current_text)
            print("Update detected and notified.")
        else:
            print("No changes found.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    monitor()
