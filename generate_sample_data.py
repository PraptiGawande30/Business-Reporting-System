import pandas as pd
import numpy as np
import os
from datetime import datetime, timedelta

def create_sample_data():
    folder = "raw_data"
    if not os.path.exists(folder):
        os.makedirs(folder)

    # Generate sample sales data
    rows = 100
    start_date = datetime(2023, 1, 1)
    
    data = {
        'date': [start_date + timedelta(days=np.random.randint(0, 365)) for _ in range(rows)],
        'product': np.random.choice(['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Printer', 'Webcam'], rows),
        'amount': np.random.uniform(10, 1500, rows).round(2),
        'employee_id': np.random.randint(101, 110, rows),
        'region': np.random.choice(['North', 'South', 'East', 'West', 'Central'], rows),
        'category': np.random.choice(['Electronics', 'Accessories', 'Office'], rows)
    }

    df = pd.DataFrame(data)
    df = df.sort_values('date')
    
    file_path = os.path.join(folder, "sample_sales_data.xlsx")
    df.to_excel(file_path, index=False)
    print(f"Sample data created at: {file_path}")

if __name__ == "__main__":
    create_sample_data()
