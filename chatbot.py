
import random
from datetime import datetime

# ─────────────────────────────────────────────
# Response Rules
# ─────────────────────────────────────────────

RESPONSES = {
    # Greetings
    ("hello", "hi", "hey", "howdy", "hiya", "greetings"): [
        "Hi there! 😊 How can I help you?",
        "Hello! Great to see you! What's up?",
        "Hey! I'm here and ready to chat! 👋",
    ],

    # How are you
    ("how are you", "how are you doing", "how do you do",
     "how's it going", "what's up", "wassup", "sup"): [
        "I'm doing great, thanks for asking! 😄 How about you?",
        "All good on my end! Ready to help. 🚀",
        "Fantastic! What can I do for you today?",
    ],

    # Name
    ("what is your name", "what's your name", "who are you",
     "tell me your name", "your name"): [
        "I'm CodeBot 🤖 — your friendly CodeAlpha chatbot!",
        "They call me CodeBot! Nice to meet you! 😊",
    ],

    # What can you do
    ("what can you do", "help", "what do you do",
     "capabilities", "features", "how can you help"): [
        "I can chat with you, answer basic questions, tell jokes, and share the time! 😎",
        "I'm a simple chatbot who loves a good conversation. Ask me anything!",
    ],

    # Time
    ("what time is it", "current time", "time", "what's the time"): [
        f"It's {datetime.now().strftime('%I:%M %p')} right now! ⏰",
    ],

    # Date
    ("what is today's date", "what's the date", "today's date",
     "date today", "what day is it"): [
        f"Today is {datetime.now().strftime('%A, %B %d, %Y')}! 📅",
    ],

    # Jokes
    ("tell me a joke", "joke", "make me laugh", "say something funny"): [
        "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
        "Why did the Python programmer get glasses? Because he couldn't C! 👓",
        "How many programmers does it take to change a light bulb? None — that's a hardware problem! 💡",
        "Why is Python the best language? Because it's hiss-terically good! 🐍",
    ],

    # CodeAlpha
    ("codealpha", "what is codealpha", "tell me about codealpha"): [
        "CodeAlpha is a leading software development company focused on building scalable solutions! 🚀",
        "CodeAlpha empowers interns with real-world Python projects and expert mentorship! 💻",
    ],

    # Python
    ("python", "what is python", "tell me about python"): [
        "Python is an amazing, beginner-friendly programming language! 🐍 Great for web dev, data science, AI, and more.",
        "Python is powerful yet simple. No wonder it's the world's most popular language! 🌍",
    ],

    # Favourite things
    ("what is your favorite color", "favorite color"): [
        "I'd say blue — like a calm, clear terminal! 💙",
    ],

    ("what is your favorite language", "favorite programming language", "best language"): [
        "Python, obviously! 🐍 It's clean, powerful, and just makes sense.",
    ],

    # Compliments
    ("you are great", "you're great", "you're awesome",
     "good bot", "nice bot", "well done"): [
        "Aww, thank you! You're pretty awesome yourself! 🌟",
        "That means a lot! You just made my day! 😄",
    ],

    # Goodbye
    ("bye", "goodbye", "see you", "see ya", "exit",
     "quit", "later", "take care", "farewell"): [
        "Goodbye! Have an amazing day! 👋",
        "See you later! Come back anytime! 😊",
        "Bye bye! Take care! 🌟",
    ],
}

FALLBACK_RESPONSES = [
    "Hmm, I'm not sure about that. Could you rephrase? 🤔",
    "Interesting! I don't have an answer for that yet. Try asking something else!",
    "I'm still learning! Can you ask me something else? 😊",
    "That's beyond my current knowledge. But I'm always improving! 🚀",
]


def get_response(user_input):
    user_input = user_input.strip().lower()

    # Check goodbye to signal exit
    goodbye_triggers = ("bye", "goodbye", "see you", "see ya",
                        "exit", "quit", "later", "farewell")
    is_goodbye = any(trigger in user_input for trigger in goodbye_triggers)

    for triggers, replies in RESPONSES.items():
        if any(trigger in user_input for trigger in triggers):
            # Re-generate time/date dynamically
            if "time" in triggers and "time" in user_input:
                return f"It's {datetime.now().strftime('%I:%M %p')} right now! ⏰", is_goodbye
            if "date" in triggers and ("date" in user_input or "day" in user_input):
                return f"Today is {datetime.now().strftime('%A, %B %d, %Y')}! 📅", is_goodbye

            return random.choice(replies), is_goodbye

    return random.choice(FALLBACK_RESPONSES), False


def main():
    print("=" * 50)
    print("     🤖 Welcome to CodeBot — CodeAlpha")
    print("=" * 50)
    print("  Chat with me! Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            print("CodeBot: Please say something! 😊\n")
            continue

        response, should_exit = get_response(user_input)
        print(f"CodeBot: {response}\n")

        if should_exit:
            break


if __name__ == "__main__":
    main()
