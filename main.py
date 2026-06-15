import os
import pandas as pd
from datetime import datetime
from ingest import load_excel_files
from clean import clean_dataframe
from database import MySQLClient
from analysis import calculate_metrics, generate_visualizations
from email_sender import send_email
from telegram_bot import notify_telegram
from config import Config

DATA_FOLDER = "raw_data"

def run_pipeline():
    print(f"\n--- Starting Pipeline Run: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---")
    
    # 1. Load raw files
    print("Loading raw data...")
    raw_dfs = load_excel_files(DATA_FOLDER)
    if not raw_dfs:
        print("No Excel files found in 'raw_data/' folder. Please place files there.")
        return

    # 2. Clean and combine data
    print("Cleaning and combining data...")
    cleaned_dfs = [clean_dataframe(df) for df in raw_dfs]
    df = pd.concat(cleaned_dfs, ignore_index=True)
    print(f"Total rows processed: {len(df)}")

    # 3. Store in MySQL
    print("Connecting to MySQL and storing data...")
    try:
        db = MySQLClient()
        db.create_tables()
        db.insert_dataframe(df, "sales")
        db.close()
    except Exception as e:
        print(f"Database step failed: {e}")

    # 4. Analysis & Visualizations
    print("Generating analysis and charts...")
    metrics = calculate_metrics(df)
    chart_paths = generate_visualizations(df)

    # 5. Prepare report content
    subject = f"Business Report - {datetime.now().strftime('%Y-%m-%d')}"
    
    body = f"Hello,\n\nHere is your automated business report for {datetime.now().strftime('%Y-%m-%d %H:%M')}.\n\n"
    if metrics:
        body += "--- Key Metrics ---\n"
        body += f"Total Sales: ${metrics.get('total_sales', 0):,.2f}\n"
        body += f"Average Sale: ${metrics.get('avg_sale', 0):,.2f}\n"
        body += f"Top Product: {metrics.get('top_product', 'N/A')}\n\n"
    
    body += "Please see the attached charts for more details.\n\nBest Regards,\nAutomated Reporting System"

    telegram_msg = f"*Automated Business Report*\n\n"
    if metrics:
        telegram_msg += f"💰 *Total Sales:* `${metrics.get('total_sales', 0):,.2f}`\n"
        telegram_msg += f"📊 *Avg Sale:* `${metrics.get('avg_sale', 0):,.2f}`\n"
        telegram_msg += f"🏆 *Top Product:* `{metrics.get('top_product', 'N/A')}`\n"
    telegram_msg += f"\n_Generated on {datetime.now().strftime('%Y-%m-%d %H:%M')}_"

    # 6. Send Notifications
    print("Sending email...")
    send_email(subject, body, chart_paths)

    print("Sending Telegram message...")
    notify_telegram(telegram_msg, chart_paths)

    print(f"--- Pipeline Completed Successfully: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} ---\n")

if __name__ == "__main__":
    # Ensure raw_data folder exists
    if not os.path.exists(DATA_FOLDER):
        os.makedirs(DATA_FOLDER)
        print(f"Created '{DATA_FOLDER}' folder. Please add Excel files and run again.")
    else:
        run_pipeline()
