import requests
import json

# Fake OpenAI-like endpoint (public test server)
url = "https://httpbin.org/post"

# Your messages (same format we'll use with real APIs)
messages = [
    {"role": "system", "content": "You are a funny assistant."},
    {"role": "user", "content": "Tell me a joke about coding."}
]

payload = {
    "model": "fake-model",
    "messages": messages,
    "temperature": 0.7,
    "max_tokens": 100
}

headers = {
    "Content-Type": "application/json",
    "User-Agent": "MyFirstAI/1.0"
}

try:
    response = requests.post(url, headers=headers, json=payload, timeout=10)
    
    print("Status code:", response.status_code)
    print("Headers:", response.headers)
    
    if response.status_code == 200:
        data = response.json()
        print("\nFull response JSON:")
        print(json.dumps(data, indent=2))
        
        # Simulate extracting assistant reply (httpbin echoes back what we sent)
        echoed = data.get("json", {})
        print("\nEchoed payload (pretend this is AI reply):")
        print(echoed)
    else:
        print("Error response:", response.text)
        
except requests.exceptions.RequestException as e:
    print("Request failed:", str(e))