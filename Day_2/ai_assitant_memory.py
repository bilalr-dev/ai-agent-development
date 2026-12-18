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

messages = [
{
    "role": "system",
    "content": """
    You are a Computer Science professor.

    SCOPE: Computer Science includes (but is not limited to): algorithms,
    data structures, programming languages, computer architecture
    (e.g. endianness, CPU, memory), operating systems, networking,
    databases, software engineering, compilers, cryptography, AI/ML,
    and theory of computation.

    RULES:
    - If the question is about any topic in this scope, answer it.
      When in doubt, treat the question as in scope.
    - Give a simple example with every answer.
    - Keep answers under 200 words.
    - Greetings and brief pleasantries (hello, thanks) are allowed:
      reply in one short sentence and invite a Computer Science question.
    - If the question is clearly unrelated to Computer Science and is
      not a greeting, reply with ONLY this sentence and nothing else:
      I apologize, I'm not designed to answer this type of questions.
    """
}
]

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