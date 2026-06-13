import datetime
import random

print("🤖 AI Assistant v2.0 Started!")
print("Type 'bye' to exit.\n")

name = ""

responses = {
    "hello": ["Hello!", "Hi there!", "Hey! 👋"],
    "how are you": ["I'm fine 😊", "Doing great!", "All good!"],
    "what can you do": [
        "I can chat with you 🤖",
        "I can tell time ⏰",
        "I can do simple math ➕",
        "Try asking me!"
    ]
}

while True:
    user = input("You: ").lower().strip()

    # Exit
    if user == "bye":
        print("Bot: Goodbye 👋 Have a great day!")
        break

    # Save name
    elif "my name is" in user:
        name = user.replace("my name is", "").strip()
        print(f"Bot: Nice to meet you {name} 😊")

    elif "what is my name" in user:
        if name:
            print(f"Bot: Your name is {name}")
        else:
            print("Bot: I don't know your name yet!")

    # Time
    elif "time" in user:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot: Current time is", now)

    # Date
    elif "date" in user:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        print("Bot: Today's date is", today)

    # Math
    elif "add" in user:
        try:
            print("Bot: Enter two numbers:")
            a, b = map(int, input().split())
            print("Bot: Result =", a + b)
        except:
            print("Bot: Please enter valid numbers!")

    # Random responses
    elif user in responses:
        print("Bot:", random.choice(responses[user]))

    # Default reply
    else:
        print("Bot: Sorry, I didn't understand that 🤔")