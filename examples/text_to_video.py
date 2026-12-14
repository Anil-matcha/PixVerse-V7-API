#!/usr/bin/env python3
"""Submit a PixVerse text-to-video job on Muapi and poll for the result.

Usage: MUAPI_API_KEY=... [MODEL=pixverse-v6-t2v] python3 text_to_video.py "your prompt"
"""
import os, sys, time
import requests

BASE = "https://api.muapi.ai/api/v1"
KEY = os.environ["MUAPI_API_KEY"]
MODEL = os.environ.get("MODEL", "pixverse-v6-t2v")
HEADERS = {"x-api-key": KEY, "Content-Type": "application/json"}

prompt = sys.argv[1] if len(sys.argv) > 1 else "A paper boat drifting down a rainy city street, cinematic"
r = requests.post(f"{BASE}/{MODEL}", headers=HEADERS, json={
    "prompt": prompt, "aspect_ratio": "16:9", "resolution": "720p", "duration": 5,
}, timeout=60)
r.raise_for_status()
request_id = r.json()["request_id"]
print("request_id:", request_id)

while True:
    res = requests.get(f"{BASE}/predictions/{request_id}/result", headers=HEADERS, timeout=60).json()
    status = res.get("status")
    print("status:", status)
    if status == "completed":
        print(res.get("outputs"))
        break
    if status == "failed":
        sys.exit(f"failed: {res}")
    time.sleep(5)
