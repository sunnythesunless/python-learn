import requests
import json

API_KEY = "your_api_key_here"  # Replace with your actual API key
url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

messages = [
    {"role": "system", "content": "You are a savage, funny assistant."},
    {"role": "user", "content": "Roast me in one sentence."}
]

payload = {
    "model": "llama-3.3-70b-versatile",   # or "mixtral-8x7b-32768"
    "messages": messages,
    "temperature": 0.9,
    "max_tokens": 150
}

try:
    response = requests.post(url, headers=headers, json=payload, timeout=20)
    response.raise_for_status() # raises if not 200
    
    data = response.json()
    assistant_reply = data["choices"][0]["message"]["content"]
    
    print("Assistant reply:")
    print(assistant_reply)
    
    # Add to history (real usage pattern)
    messages.append({"role": "assistant", "content": assistant_reply})
    print("\nUpdated messages:")
    print(json.dumps(messages, indent=2))
    
except requests.exceptions.HTTPError as e:
    print("API error:", response.status_code, response.text)
except Exception as e:
    print("Request failed:", str(e))