from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

close_commands = [
    "goodbye",
    "bye",
    "see you",
    "take care",
    "see you later",
    "have a nice day",
    "thanks",
    "bye for now",
    "see you soon",
    "quit",
]
messages = []

while True:
    user_message = input("User says: ")
    if user_message.strip().lower() in close_commands:
        print("Assistant says: Bye!")
        break

    messages.append(
        {
            "role": "user",
            "content": user_message,
        }
    )

    response = client.chat.completions.create(
        model = os.getenv("MODEL"),
        messages = messages,
    )

    assistant_reply = response.choices[0].message.content
    messages.append(
        {
            "role": "assistant",
            "content": assistant_reply,
        }
    )
    print(f"Assistant says: {assistant_reply}")