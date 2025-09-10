from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from models import URLRequest
from query import get_and_increment_counter, insert_short_url, get_long_url
from encryption import encode_base62
from urllib.parse import urlparse
import re
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

import os

# Determine base URL
if os.getenv("ENV") == "PROD":
    BASE_URL = "https://click.com"
else:
    BASE_URL = "http://localhost:8000"  # local testing

app = FastAPI()

app.mount("/static", StaticFiles(directory="pages"), name="static")

@app.get("/")
async def serve_ui():
    return FileResponse("pages/index.html")

@app.post("/get-short-url")
async def getShortURL(request: URLRequest):
    longURL = request.url

    if not longURL.startswith(("http://", "https://")):
        longURL = "http://" + longURL

    url_pattern = re.compile(r"^(http://|https://)?[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}(/.*)?$")
    if not url_pattern.match(longURL):
        raise HTTPException(status_code=400, detail="Invalid URL format")

    parsed = urlparse(longURL)
    hostname = parsed.hostname
    forbidden_hosts = ["localhost", "127.0.0.1"]
    if hostname in forbidden_hosts or (hostname and hostname.startswith("192.168.")):
        raise HTTPException(status_code=400, detail="Invalid host")

    if len(longURL) > 2048:
        raise HTTPException(status_code=400, detail="URL too long")
    
    count = get_and_increment_counter()
    code = encode_base62(count)
    code = f"{code.rjust(6, '0')}"

    insert_short_url(code, longURL)
    shortURL = f"{BASE_URL}/{code.rjust(6, '0')}"
    return {"shortURL": shortURL}

@app.get("/{shortURL}")
async def redirectURL(shortURL: str):
    if shortURL == "test":
        return test()
         
    long_url = get_long_url(shortURL)

    if not long_url:
        raise HTTPException(status_code=404, detail="Short URL not found")
    
    return RedirectResponse(url=long_url,status_code=301)

@app.get("/test")
def test():
    return {"message": "Server is running..."}
