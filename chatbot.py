import nltk
from nltk.chat.util import Chat, reflections

# Download required data (run once)
nltk.download('punkt')

# Define chatbot patterns and responses
pairs = [
    [
        r"hi|hello|hey",
        ["Hello! 👋", "Hi there!", "Hey! How can I help you?"]
    ],
    [
        r"what is your name?",
        ["I am a chatbot created using Python.", "You can call me AI Bot 🤖"]
    ],
    [
        r"how are you?",
        ["I'm doing great! 😊", "All good! How about you?"]
    ],
    [
        r"what can you do?",
        ["I can answer your questions and chat with you!"]
    ],
    [
        r"(.*) your creator?",
        ["I was created by a CSE student as part of an internship project."]
    ],
    [
        r"bye|exit|quit",
        ["Bye! Have a nice day 👋", "Goodbye!"]
    ],
    [
        r"(.*)",
        ["Sorry, I didn't understand that 🤔", "Can you rephrase that?"]
    ]
]

# Create chatbot
chatbot = Chat(pairs, reflections)

# Start chat
print("🤖 AI Chatbot (type 'bye' to exit)")
chatbot.converse()