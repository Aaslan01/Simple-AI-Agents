

"""
🤖 Simple AI Agent - Day 1 GitHub Commit
Uses Google Gemini (FREE API!)
Get your key at: aistudio.google.com
"""

from google import genai

# 🔑 Paste your Gemini API key here
API_KEY = "API KEY"

client = genai.Client(api_key=API_KEY)

SYSTEM_PROMPT = """You are a helpful AI agent. When given a goal:
1. Break it into clear steps
2. Execute each step one by one
3. After all steps, give a final summary

Format your response as:
PLAN:
- Step 1: ...
- Step 2: ...
- Step 3: ...

EXECUTION:
[Work through each step with your reasoning]

RESULT:
[Final answer/summary]"""


def run_agent(goal: str):
    """Simple AI Agent: Think → Plan → Execute"""

    print(f"\n🎯 Goal: {goal}")
    print("=" * 50)
    print("\n🧠 Agent is thinking...")

    chat = client.chats.create(model="gemini-2.0-flash")

    # First message: give the goal
    response = chat.send_message(f"{SYSTEM_PROMPT}\n\nAccomplish this goal: {goal}")
    print("\n📋 Agent Response:")
    print(response.text)

    # Multi-turn follow-up
    print("\n" + "=" * 50)
    follow_up = input("\n💬 Any follow-up? (press Enter to skip): ").strip()

    if follow_up:
        response2 = chat.send_message(follow_up)
        print("\n🤖 Agent:")
        print(response2.text)

    print("\n✅ Agent task complete!")


def main():
    print("🤖 SIMPLE AI AGENT (Powered by Gemini)")
    print("========================================")

    examples = [
        "Write a short poem about coding",
        "Explain how to make tea in 3 steps",
        "Create a simple workout plan for beginners"
    ]

    print("Example goals:")
    for i, ex in enumerate(examples, 1):
        print(f"  {i}. {ex}")

    print()
    goal = input("Enter your goal (or pick 1/2/3): ").strip()

    if goal in ["1", "2", "3"]:
        goal = examples[int(goal) - 1]

    if not goal:
        goal = examples[0]

    run_agent(goal)


if __name__ == "__main__":
    main()