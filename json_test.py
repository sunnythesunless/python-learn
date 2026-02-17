import json

# Your conversation list (example)
conversation = [
    {"role": "system", "content": "You are a helpful assistant."},
    {"role": "user", "content": "What's the capital of France?"},
    {"role": "assistant", "content": "Paris."}
]

# 1. Convert Python list[dict] → JSON string
json_string = json.dumps(conversation, indent=2)
print("JSON string:")
print(json_string)

# 2. Save to file (optional but good practice)
with open("conversation.json", "w", encoding="utf-8") as f:
    json.dump(conversation, f, indent=2)
print("\nSaved to conversation.json")

# 3. Load back from JSON string
loaded_list = json.loads(json_string)
print("\nLoaded back as Python:")
print(loaded_list)

# 4. Add message → dump again
conversation.append({"role": "user", "content": "And of Japan?"})
new_json = json.dumps(conversation, indent=2)
print("\nUpdated JSON:")
print(new_json)