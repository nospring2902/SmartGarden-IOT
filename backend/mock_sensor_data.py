import argparse
import random
import time
from datetime import datetime

import mysql.connector


def get_db_config():
    # Keep defaults aligned with app.py
    return {
        "host": "localhost",
        "user": "root",
        "password": "123456789",
        "database": "gardenpy",
    }


def insert_row(conn):
    temperature = round(random.uniform(18.0, 30.0), 1)
    humidity = round(random.uniform(40.0, 90.0), 1)
    light_percentage = round(random.uniform(0.0, 100.0), 1)
    moisture = round(random.uniform(30.0, 90.0), 1)

    sql = (
        "INSERT INTO sensor_data (temperature, humidity, light_percentage, moisture) "
        "VALUES (%s, %s, %s, %s)"
    )

    with conn.cursor() as cursor:
        cursor.execute(sql, (temperature, humidity, light_percentage, moisture))
    conn.commit()

    print(
        f"[{datetime.now().strftime('%H:%M:%S')}] inserted: "
        f"temp={temperature}C hum={humidity}% light={light_percentage}% moist={moisture}%"
    )


def main():
    parser = argparse.ArgumentParser(
        description="Insert mock sensor_data rows into MySQL for dashboard demo (no hardware)."
    )
    parser.add_argument("--once", action="store_true", help="Insert a single row then exit")
    parser.add_argument(
        "--interval",
        type=float,
        default=5.0,
        help="Seconds between inserts when looping (default: 5)",
    )
    args = parser.parse_args()

    db_config = get_db_config()

    try:
        conn = mysql.connector.connect(**db_config)
    except Exception as e:
        raise SystemExit(
            "Failed to connect to MySQL. Check that MySQL is running and that the credentials in "
            "backend/app.py match your local setup. Error: "
            + str(e)
        )

    try:
        insert_row(conn)
        if args.once:
            return
        while True:
            time.sleep(args.interval)
            insert_row(conn)
    finally:
        conn.close()


if __name__ == "__main__":
    main()
