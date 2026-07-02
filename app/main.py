"""
SupportAI - Day 1 Skeleton
A CLI that will later become our AI customer support bot.
Today: just a conversation loop with no AI (that's Day 2).
"""

def get_response(user_message: str) -> str:
    """
    Placeholder for what will become an OpenAI API call on Day 2.
    For now, it just echoes back so we can test the conversation loop.
    """
    return f"[echo] You said: {user_message}"


def run_chat_loop():
    print("SupportAI CLI (Day 1 skeleton) — type 'exit' to quit")
    conversation_history = []  # we'll store {role, content} dicts here — same shape OpenAI expects

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "exit":
            print("Session ended.")
            break

        if not user_input:
            continue

        conversation_history.append({"role": "user", "content": user_input})

        reply = get_response(user_input)

        conversation_history.append({"role": "assistant", "content": reply})
        print(f"Bot: {reply}")


if __name__ == "__main__":
    run_chat_loop()