import json
import os
import requests
from engine.measurements import DEFAULTS

URL = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.8-flash:generateContent"
SYSTEM = ("You are a pattern-making assistant for knit T-shirts. Turn the request into body "
          f"measurements in cm. Reply with JSON only, using these keys: {list(DEFAULTS)}. "
          f"Size M defaults: {DEFAULTS}. 'ease' is extra chest room (slim 4, regular 10, oversized 22).")

def parse_request(text):
    r = requests.post(URL, timeout=60, headers={"x-goog-api-key": os.environ["GEMINI_API_KEY"]},
        json={"systemInstruction": {"parts": [{"text": SYSTEM}]},
              "contents": [{"parts": [{"text": text}]}],
              "generationConfig": {"responseMimeType": "application/json"}})
    r.raise_for_status()
    parts = r.json()["candidates"][0]["content"]["parts"]
    data = json.loads("".join(p.get("text", "") for p in parts))
    return {k: float(v) for k, v in data.items() if k in DEFAULTS}
