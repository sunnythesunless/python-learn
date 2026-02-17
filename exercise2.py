blocked_keyword = ["hack", "password", "inject"]

def is_input_safe(user_input):
    query_lower = user_input.lower()
    
    for word in blocked_keyword:
        if word in query_lower:
            print("Input contains blocked keyword:", word)
            return False
        
    return True

print(is_input_safe("How to hack a computer?"))