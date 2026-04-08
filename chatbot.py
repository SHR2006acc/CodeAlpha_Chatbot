def ai_respond(user):
    user = user.lower()

    if "hello" in user or "hi" in user:
        return "Hello, nice to meet you!"

    elif "how" in user and ("you" in user or "u" in user) and "doing" in user:
        return "I am doing great, what about you?"

    elif "nice" in user and "meet" in user:
        return "Glad to hear! How can I help you today?"

    elif "i am" in user or "doing" in user or "good" in user or "fine" in user:
        return "Glad to hear!"

    elif "are" in user and "ai" in user:
        return "Yes, I am HT-AI bot."

    elif "introduce" in user or ("who" in user and ("you" in user or "u" in user)):
        return "I am an AI bot built to chat with you and help answer your questions."

    elif ("how" in user or "what" in user) and ("old" in user or "age" in user):
        return "I am an AI, I do not have a specific age."

    elif "name" in user:
        return "My name is HT-AI chatbot. You can call me HT."

    elif "human" in user or "real" in user:
        return "I am an AI chatbot built by Rayan. I am not a real human."

    elif "bye" in user:
        return "Goodbye, see you soon!"

    else:
        return "Sorry, I didn't understand that."


def main():
    print("-> AI : Welcome to HT-AI chatbot, how can I help you?")
    
    while True:
        user = input("-> You : ")

        if user.lower() == "exit":
            print("-> AI : Goodbye!")
            break

        print(f"-> AI : {ai_respond(user)}")


main()