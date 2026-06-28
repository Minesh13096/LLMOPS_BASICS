from openai import OpenAI

from config import GROQ_API_KEY, GROQ_BASE_URL, GROQ_MODEL, load_system_prompt


def call_groq(messages: list[dict], temperature: float = 0.3, max_tokens: int = 700) -> str:
    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing. Add it to your .env file.")

    client = OpenAI(api_key=GROQ_API_KEY, base_url=GROQ_BASE_URL)

    response = client.chat.completions.create(
        model=GROQ_MODEL,
        messages=messages,
        temperature=temperature,
        max_tokens=max_tokens,
    )

    return response.choices[0].message.content or ""


def main():
    print("\n=== Level 1: Groq CLI Chat ===")
    print("Type 'exit' or 'quit' to stop.\n")

    messages = [
        {"role": "system", "content": load_system_prompt()}
    ]

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Bye!")
            break

        if not user_input:
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            answer = call_groq(messages)
            messages.append({"role": "assistant", "content": answer})
            print(f"AI: {answer}\n")
        except Exception as exc:
            print(f"ERROR: {exc}\n")


if __name__ == "__main__":
    main()
