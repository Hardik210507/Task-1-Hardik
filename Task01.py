import random
def clean_input(user_input):
    return user_input.lower().strip()
def get_bot_response(user_input):
    responses = {
        "hello": [
            "Hi there! How can I help you today?",
            "Hello! Nice to meet you.",
            "Hey! What would you like to know?"
        ],

        "hi": [
            "Hello!",
            "Hi! How are you?",
            "Hey there!"
        ],

        "how are you": [
            "I'm doing great! Thanks for asking.",
            "I'm just a chatbot, but I'm working perfectly!",
            "I'm good! Ready to chat with you."
        ],

        "what is ai": [
            "AI stands for Artificial Intelligence. It allows machines to perform tasks that usually need human intelligence."
        ],

        "what is your name": [
            "My name is RuleBot, your first AI chatbot."
        ],

        "who created you": [
            "I was created by Hardik as part of an Artificial Intelligence project."
        ],

        "help": [
            "You can ask me things like: hello, what is ai, how are you, what is your name, or bye."
        ],

        "bye": [
            "Goodbye! Have a great day."
        ],

        "exit": [
            "Exiting chatbot. See you soon!"
        ],

        "quit": [
            "Chatbot closed. Goodbye!"
        ]
    }

    if user_input in responses:
        return random.choice(responses[user_input])
    else:
        return "Sorry, I do not understand that. Try typing 'help'."
def chatbot():
    print("===================================")
    print("        Welcome to RuleBot 🤖       ")
    print("===================================")
    print("Type 'help' to see what I can answer.")
    print("Type 'bye', 'exit', or 'quit' to stop.\n")

    while True:
        raw_input = input("You: ")
        user_input = clean_input(raw_input)

        response = get_bot_response(user_input)
        print("Bot:", response)

        if user_input in ["bye", "exit", "quit"]:
            break


chatbot()