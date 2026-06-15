import mysql.connector
from mysql.connector import Error
from config import Config
import pandas as pd

class MySQLClient:
    def __init__(self):
        try:
            # First connect without DB to ensure it exists
            self.conn = mysql.connector.connect(
                host=Config.DB_HOST,
                port=Config.DB_PORT,
                user=Config.DB_USER,
                password=Config.DB_PASSWORD
            )
            self.cursor = self.conn.cursor()
            self.cursor.execute(f"CREATE DATABASE IF NOT EXISTS {Config.DB_NAME}")
            self.conn.database = Config.DB_NAME
            print(f"Connected to database: {Config.DB_NAME}")
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            raise

    def create_tables(self):
        """Create sample tables if they don't exist."""
        try:
            # Sample sales table
            create_sales_table = """
            CREATE TABLE IF NOT EXISTS sales (
                id INT AUTO_INCREMENT PRIMARY KEY,
                date DATE,
                product VARCHAR(255),
                amount DOUBLE,
                employee_id INT,
                region VARCHAR(100),
                category VARCHAR(100)
            );
            """
            self.cursor.execute(create_sales_table)
            self.conn.commit()
            print("Tables checked/created successfully.")
        except Error as e:
            print(f"Error creating tables: {e}")

    def insert_dataframe(self, df: pd.DataFrame, table_name: str):
        """Insert a pandas DataFrame into the specified MySQL table."""
        if df.empty:
            return

        try:
            # Replace 'N/A' with None for SQL NULL
            df_sync = df.replace('N/A', None)
            
            cols = ",".join([f"`{c}`" for c in df_sync.columns])
            placeholders = ",".join(["%s"] * len(df_sync.columns))
            insert_stmt = f"INSERT INTO {table_name} ({cols}) VALUES ({placeholders})"
            
            data = [tuple(x) for x in df_sync.values]
            
            self.cursor.executemany(insert_stmt, data)
            self.conn.commit()
            print(f"Inserted {len(data)} rows into {table_name}.")
        except Error as e:
            print(f"Error inserting data: {e}")

    def query(self, sql: str, params=None):
        try:
            self.cursor.execute(sql, params or ())
            return self.cursor.fetchall()
        except Error as e:
            print(f"Error executing query: {e}")
            return []

    def close(self):
        if self.conn.is_connected():
            self.cursor.close()
            self.conn.close()
            print("MySQL connection closed.")
