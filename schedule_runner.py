import schedule
import time
import os
from main import run_pipeline
from dotenv import load_dotenv

load_dotenv()
SCHEDULE_TIME = os.getenv("SCHEDULE_TIME", "09:00")

def job():
    print(f"Scheduled run triggered at {time.strftime('%Y-%m-%d %H:%M:%S')}")
    run_pipeline()

# Schedule the pipeline
schedule.every().day.at(SCHEDULE_TIME).do(job)

print(f"Pipeline Scheduler started. Waiting for {SCHEDULE_TIME}...")
print("Press Ctrl+C to stop.")

if __name__ == "__main__":
    while True:
        schedule.run_pending()
        time.sleep(60) # Check every minute
