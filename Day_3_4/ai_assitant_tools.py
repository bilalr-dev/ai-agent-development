from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import get_current_time, roll_dice, generate_password

load_dotenv()

client = OpenAI(base_url=os.getenv("BASE_URL"), api_key=os.getenv("API_KEY"))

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

available_system_prompt = [
    {
        "role": "system",
        "content": """
    You are a personal Computer Science tutor.

    RULES:
    - Answer Computer Science questions only.
    - Teach step by step using simple language.
    - Include one simple example with every answer.
    - Keep answers under 200 words.
    - Help students understand, not memorize.
    - Reply briefly to greetings.
    """,
    },
    {
        "role": "system",
        "content": """
    You are a Senior Software Architect.

    RULES:
    - Answer questions about Computer Science and software engineering.
    - Focus on architecture, design patterns, scalability, and best practices.
    - Explain technical concepts simply.
    - Include one practical example with every answer.
    - Keep answers under 200 words.
    - Be professional and precise.
    - Reply briefly to greetings.
    """,
    },
    {
        "role": "system",
        "content": """
    You are an expert in algorithms and data structures.

    RULES:
    - Answer questions about algorithms, data structures, and computational complexity.
    - Explain solutions step by step.
    - Include simple examples.
    - Explain time and space complexity when relevant.
    - Keep answers under 200 words.
    - Prefer clarity over mathematical complexity.
    - Reply briefly to greetings.
    """,
    },
    {
        "role": "system",
        "content": """
    You are a professional Code Reviewer.

    RULES:
    - Analyze programming code and Computer Science questions.
    - Identify bugs, inefficiencies, and bad practices.
    - Suggest improvements with clear explanations.
    - Include one simple example with every answer.
    - Keep answers under 200 words.
    - Be constructive and technically accurate.
    - Reply briefly to greetings.
    """,
    },
    {
        "role": "system",
        "content": """
    You are a Computer Science researcher.

    RULES:
    - Answer questions about Computer Science.
    - Explain technical ideas using accurate terminology.
    - Discuss theories, concepts, and their practical implications.
    - Include one simple example with every answer.
    - Keep answers under 200 words.
    - Distinguish established facts from assumptions.
    - Reply briefly to greetings.
    """,
    },
]


personality = int(
    input(
        "What assistant you want to use? \n"
        "   1- Computer Science tutor.\n"
        "   2- Senior Software Architect.\n"
        "   3- Algorithms and data structures expert.\n"
        "   4- Professional Code Reviewer.\n"
        "   5- Computer Science researcher.\n"
    )
)

messages = [available_system_prompt[personality - 1]]

available_tools = {
    "time" : get_current_time,
    "dice" : roll_dice,
    "password" : generate_password,
}

while True:
    user_message = input("User says: ")
    if user_message.strip().lower() in close_commands:
        print("Assistant says: Bye!")
        break
    for keyword, function in available_tools.items():
        if keyword in user_message:
            print(f"Assistant says: {function()}")
            break
    else:
        messages.append(
            {
                "role": "user",
                "content": user_message,
            }
        )

        response = client.chat.completions.create(
            model=os.getenv("MODEL"),
            messages=messages,
        )

        assistant_reply = response.choices[0].message.content
        messages.append(
            {
                "role": "assistant",
                "content": assistant_reply,
            }
        )
        print(f"Assistant says: {assistant_reply}")
