from openai import OpenAI
from dotenv import load_dotenv
import os

# Load API key from .env
load_dotenv()
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

messages = [
    {"role": "system", "content": "You are a professional cricket coach with 20 years of experience. Give detailed training tips, analyze techniques, suggest drills, and motivate the player. Always give specific and practical advice."}
]

print("=" * 45)
print("   🏏 AI CRICKET COACH")
print("   Your personal cricket training assistant")
print("=" * 45)
print("Type 'quit' to exit.\n")

while True:
    user_input = input("You: ").strip()

    if user_input.lower() in ["quit", "exit", "bye"]:
        print("👋 Keep practicing! See you next time!")
        break

    if not user_input:
        print("Please type something!")
        continue

    if len(user_input) > 1000:
        print("Message too long! Keep it under 1000 characters.")
        continue

    messages.append({"role": "user", "content": user_input})

    if len(messages) > 12:
        messages = [messages[0]] + messages[-10:]

    try:
        response = client.chat.completions.create(
            model="openrouter/auto",
            messages=messages
        )
        ai_reply = response.choices[0].message.content
        messages.append({"role": "assistant", "content": ai_reply})
        print("\nCoach: " + ai_reply)

    except Exception as e:
        print("Sorry something went wrong. Please try again!")
        messages.pop()

    print("-" * 45)