conversation_history = [
    {
        "role": "user",
        "content": "RAG retrieves external knowledge. Fine-tuning changes model weights."
    }
]

def get_last_message(history):
    return history[-1]["content"]

print(get_last_message(conversation_history))