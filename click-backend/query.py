from datetime import datetime
from db import get_connection
from encryption import encode_base62

def get_and_increment_counter():
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT count FROM counter LIMIT 1")
    count = cur.fetchone()[0]
    
    cur.execute("UPDATE counter SET count = ?", (count + 1,))
    conn.commit()
    conn.close()
    
    return count

def insert_short_url(shortURL: str, longURL: str):
    conn = get_connection()
    cur = conn.cursor()

    createdOn = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    lastUsed = createdOn
    numberOfClicks = 0

    query = """
        INSERT INTO shortURL (shortURL, longURL, created_on, last_used, number_of_clicks) 
        VALUES (?, ?, ?, ?, ?)
    """
    cur.execute(query, (shortURL, longURL, createdOn, lastUsed, numberOfClicks))
    conn.commit()
    conn.close()

def get_long_url(short_code: str):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT longURL FROM shortURL WHERE shortURL = ?", (short_code,))
    row = cur.fetchone()

    if not row:
        conn.close()
        return None
    
    long_url = row[0]

    cur.execute("""
        UPDATE shortURL 
        SET number_of_clicks = number_of_clicks + 1, last_used = ? 
        WHERE shortURL = ?
    """, (datetime.now().strftime('%Y-%m-%d %H:%M:%S'), short_code))

    conn.commit()
    conn.close()
    return long_url
    
    