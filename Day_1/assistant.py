from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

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

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY"),
)
print("="*40)
print("My AI Agent")
print("="*40)
while True:
    user_question = input("You: \n")
    if user_question.strip().lower() in close_commands:
        print("Goodbye!")
        break
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role": "user",
                "content": user_question,
            }
        ],
    )
    print(response.choices[0].message.content)


