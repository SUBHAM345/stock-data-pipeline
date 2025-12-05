import requests
import psycopg2
import os
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

def fetch_and_store_stock_data():
    try:
        # API se data fetch karo
        api_key = os.getenv('ALPHA_VANTAGE_API_KEY')
        symbol = 'IBM'
        url = f'https://www.alphavantage.co/query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={api_key}'
        
        print(f"Fetching data for {symbol}...")
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        data = response.json()
        
        # Check for errors
        if "Error Message" in data:
            print(f"API Error: {data['Error Message']}")
            return
        
        if "Time Series (Daily)" not in data:
            print(f"No data found. Response: {data}")
            return
        
        time_series = data["Time Series (Daily)"]
        
        # Database connection
        conn = psycopg2.connect(
            host=os.getenv('POSTGRES_HOST'),
            database=os.getenv('POSTGRES_DB'),
            user=os.getenv('POSTGRES_USER'),
            password=os.getenv('POSTGRES_PASSWORD'),
            port=os.getenv('POSTGRES_PORT')
        )
        cur = conn.cursor()
        
        # Table banao agar nahi hai
        cur.execute("""
            CREATE TABLE IF NOT EXISTS stock_prices (
                id SERIAL PRIMARY KEY,
                symbol VARCHAR(10),
                date DATE,
                open_price DECIMAL,
                high_price DECIMAL,
                low_price DECIMAL,
                close_price DECIMAL,
                volume BIGINT,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                UNIQUE(symbol, date)
            )
        """)
        
        # Data insert karo
        count = 0
        for date_str, values in time_series.items():
            cur.execute("""
                INSERT INTO stock_prices (symbol, date, open_price, high_price, low_price, close_price, volume)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (symbol, date) DO UPDATE SET
                    open_price = EXCLUDED.open_price,
                    high_price = EXCLUDED.high_price,
                    low_price = EXCLUDED.low_price,
                    close_price = EXCLUDED.close_price,
                    volume = EXCLUDED.volume,
                    updated_at = CURRENT_TIMESTAMP
            """, (
                symbol,
                date_str,
                float(values['1. open']),
                float(values['2. high']),
                float(values['3. low']),
                float(values['4. close']),
                int(values['5. volume'])
            ))
            count += 1
        
        conn.commit()
        print(f"Successfully inserted/updated {count} records for {symbol}")
        
        cur.close()
        conn.close()
        
    except Exception as e:
        print(f"Error: {str(e)}")
        raise

if __name__ == "__main__":
    fetch_and_store_stock_data()