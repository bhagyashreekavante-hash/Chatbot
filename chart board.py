import random
import datetime

# Predefined responses
responses = {
    "greeting": ["Hello bro!", "Hey there!", "Hi! How can I help you?"],
    "how_are_you": ["I'm doing great!", "All good bro 😄", "Feeling awesome!"],
    "bye": ["Goodbye bro!", "See you soon!", "Take care! 👋"]
}

def chatbot():
    print("🤖 LisaBot: Hey bro! I'm your Python ChatBot.")
    print("Type 'bye' to exit.\n")

    user_name = None

    while True:
        user_input = input("You: ").lower()

        # Exit condition
        if "bye" in user_input:
            print("🤖 LisaBot:", random.choice(responses["bye"]))
            break

        # Greeting
        elif user_input in ["hi", "hello", "hey"]:
            print("🤖 LisaBot:", random.choice(responses["greeting"]))

        # How are you
        elif "how are you" in user_input:
            print("🤖 LisaBot:", random.choice(responses["how_are_you"]))

        # Ask name
        elif "my name is" in user_input:
            user_name = user_input.split("my name is")[-1].strip()
            print(f"🤖 LisaBot: Nice to meet you, {user_name}!")

        elif "what is my name" in user_input:
            if user_name:
                print(f"🤖 LisaBot: Your name is {user_name} 😎")
            else:
                print("🤖 LisaBot: I don't know your name yet.")

        # Time feature
        elif "time" in user_input:
            current_time = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"🤖 LisaBot: Current time is {current_time}")

        # Default reply
        else:
            print("🤖 LisaBot: Hmm... I don't understand that yet 🤔")

# Run the bot
chatbot()