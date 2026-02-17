conversation = [
    {"role": "user", "content": "Hi, how's it going?"},
    {"role": "assistant", "content": "Actually great, thanks!"},
    {"role": "user", "content": "Same here!"},
    {"role": "assistant", "content": "What are you doing?"},
    {"role": "user", "content": "Just coding man"},
    {"role": "assistant", "content": "Nice, keep going!"}
]

# 1. Print the last 3 messages only
print("Last 3 messages:")
print(conversation[-3:])

# 2. Print messages from index 1 to 4 (inclusive of 1, exclusive of 5)
print("\nMessages index 1 to 4:")
print(conversation[1:5])

# 3. Print every message starting from the second one
print("\nFrom second message to end:")
print(conversation[1:])

# 4. Print first two messages
print("\nFirst two:")
print(conversation[:2])

# 5. Get and print ONLY the content of the very last message
print("\nLast content only:")
print(conversation[-1]["content"])

# 6. Add one more message
conversation.append({"role": "user", "content": "You?"})

print("\nAfter append:")
print(conversation)
print("New length:", len(conversation))