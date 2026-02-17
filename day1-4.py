def add_message(conversation, role, content):
    """Add a new message to the conversation list."""
    conversation.append({"role": role, "content": content})
    return conversation  # return updated list (good habit)

def get_last_n_messages(conversation, n):
    """Return the last n messages, or all if n > len."""
    if n >= len(conversation):
        return conversation
    return conversation[-n:]

def print_conversation(conversation):
    """Pretty print the whole conversation."""
    print("Conversation history:")
    for msg in conversation:
        print(f"{msg['role'].upper()}: {msg['content']}")
    print("---")


# --- Test it ---
history = []

add_message(history, "user", "Hey what's up?")
add_message(history, "assistant", "Not much, coding.")
add_message(history, "user", "Same lol")

print_conversation(history)

# Get and print last 2 messages
recent = get_last_n_messages(history, 2)
print("\nLast 2 messages only:")
print(recent)

# Add one more and show again
add_message(history, "assistant", "Nice, keep grinding.")
print("\nAfter one more:")
print_conversation(history)