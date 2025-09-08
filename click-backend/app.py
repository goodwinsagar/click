from fastapi import FastAPI, Request, UploadFile, File
from sql import get_connection
from models import URLRequest
from encryption import encode_base62
from datetime import datetime

app = FastAPI()



@app.post("/get-short-url")
async def getShortURL(request: URLRequest):

    longURL = request.url

    print(f"data: {request.url}")
    conn = get_connection()
    cur = conn.cursor()
    
    cur.execute("SELECT count FROM counter LIMIT 1")
    count = cur.fetchone()
    code = encode_base62(count[0])
    shortURL = f"http://click/{code.rjust(6, '0')}"
    

    cur.execute(f"UPDATE counter SET count = {count[0]+1};")

    createdOn = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    lastUsed= datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    numberOfClicks = 0
    query = "INSERT INTO shortURL (shortURL, longURL, created_on, last_used, number_of_clicks) VALUES (?, ?, ?, ?, ?)"
    cur.execute(query, (shortURL, longURL, createdOn, lastUsed, numberOfClicks))
    conn.commit()


    conn.close()

    return shortURL

@app.get("/test")
def test():
    return "Server is running..."