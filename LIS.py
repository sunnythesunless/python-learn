# Start with empty list
conversation = []

# Add messages one by one (as dictionaries with "role" and "content")
conversation.append({"role": "user", "content": "Hi, how's it going?"})
conversation.append({"role": "assistant", "content": "Pretty good, you?"})
conversation.append({"role": "user", "content": "Same here!"})

# Print whole conversation
print("Full conversation:")
print(conversation)

# Print first message
print("\nFirst message:")
print(conversation[0])

# Print last message (two ways)
print("\nLast message:")
print(conversation[-1])
print(conversation[2])       # same as above since len=3

# Print length
print("\nLength:", len(conversation))

# Change the second message (index 1)
conversation[1] = {"role": "assistant", "content": "Actually great, thanks!"}

# Print updated conversation
print("\nAfter update:")
print(conversation)

# Bonus: Add a new message
conversation.append({"role": "assistant", "content": "What are you doing?"})

print("\nAfter adding one more:")
print(conversation)
print("New length:", len(conversation))


