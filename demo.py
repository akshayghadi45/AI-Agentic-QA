import requests
import os
import json

# API_KEY = os.getenv("$groq_api_key")

API_KEY = "Enter your API key here"

url = "https://api.groq.com/openai/v1/chat/completions"

payload = {
    "model": "llama-3.1-8b-instant",
    "messages": [
        {
            "role": "user",
            "content": "Reply with only one sentence saying hello."
        }
    ]
}

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

response = requests.post(url, headers=headers, data=json.dumps(payload))

print("STATUS:", response.status_code)
print("RAW RESPONSE:")
print(response.text)