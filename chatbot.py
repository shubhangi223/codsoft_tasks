"""
CodSoft AI Internship - Task 1
Project: Rule-Based Chatbot
Author: Shubhangi Shreeya

A beginner-friendly chatbot that responds to a small set of user messages.
Run with: python chatbot.py
"""

def get_bot_response(message):
    """Return a response based on the user's message."""
    message = message.strip().lower()

    if message in ("hello", "hi", "hey"):
        return "Hello! How can I help you today?"
    elif message in ("what is your name", "who are you", "your name"):
        return "I'm Shubhangi's Chatbot, a simple rule-based assistant."
    elif message in ("how are you", "how are you doing"):
        return "I'm doing well, thank you! How are you?"
    elif message in ("what can you do", "help", "your features"):
        return (
            "I can greet you, tell you my name, answer how I am, "
            "and end our conversation."
        )
    elif message in ("thank you", "thanks"):
        return "You're welcome!"
    elif message in ("bye", "goodbye", "exit", "quit"):
        return "Goodbye! Have a lovely day!"
    elif not message:
        return "Please type a message so I can respond."
    else:
        return "Sorry, I don't understand that yet. Try typing 'help'."


def main():
    print("=" * 48)
    print("       WELCOME TO SHUBHANGI'S CHATBOT")
    print("=" * 48)
    print("Type 'help' to see what I can do.")
    print("Type 'bye' to end the conversation.\n")

    while True:
        user_message = input("You: ")
        bot_response = get_bot_response(user_message)
        print("Bot:", bot_response)

        if user_message.strip().lower() in ("bye", "goodbye", "exit", "quit"):
            break


if __name__ == "__main__":
    main()
