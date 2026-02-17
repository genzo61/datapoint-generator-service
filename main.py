import os
import time
import requests
from datetime import datetime
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

URL = os.getenv("BACKEND_URL")
TZ = os.getenv("APP_TIMEZONE")

def run_generator():
    print(f"Starting data generation to {URL}...")
    session = requests.Session()
    # Toplam 20.000 veri: a1-a10000 ve b1-b10000
    prefixes = ["a", "b"]
    
    for prefix in prefixes:
        for i in range(1, 10001):
            # BURASI SENDE: 
            # 1. data_id oluştur (örn: a57)
            data_id = f"{prefix}{i}"
            value = i
            timestampUtc = datetime.utcnow().isoformat() + "Z"
            
            # 2. payload sözlüğünü hazırla (id, value, timestampUtc, timezone)
            payload = {
                "id": data_id,
                "value" : value,
                "timestampUtc" : timestampUtc,
                "timezone" : TZ,
            }
            # 3. requests.post ile gönder
            try:
                response = session.post(url=URL, json=payload)
            except requests.exceptions.RequestException as e:
                print(f"Error connecting to backend: {e}")
                return
            # İpucu: Her 1000'de bir print atmayı unutma!
            if i % 1000 == 0:
                print(f"progress : {prefix} series - {i}/10000 sent")
    
    print("Success! All 20,000 datapoints have been pushed.")            

if __name__ == "__main__":
    run_generator()


