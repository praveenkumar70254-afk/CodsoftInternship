print("Bot: Hello! Type something to start chatting.")
print("Type 'bye' to exit.\n")

while True:
    user_input = input("You: ").lower()

    if user_input == "hi" or user_input == "hello":
        print("Bot: Hello! How can I help you?")

    elif user_input == "how are you":
        print("Bot: I'm fine! Hope you are doing well.")

    elif user_input == "what is your name":
        print("Bot: I am a rule-based chatbot.")

    elif user_input == "bye":
        print("Bot: Goodbye! See you again")
        break

    else:
        print("Bot: Sorry, I didn't understand that.")