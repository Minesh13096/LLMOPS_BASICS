from groq_cli_chat import call_groq
from ollama_cli_chat import call_ollama
from config import load_system_prompt


def choose_provider() -> str:
    print("Choose provider:")
    print("1. Groq cloud")
    print("2. Ollama local")

    choice = input("Enter 1 or 2: ").strip()
    if choice == "1":
        return "groq"
    if choice == "2":
        return "ollama"
    print("Invalid choice. Defaulting to Groq.")
    return "groq"


def main():
    print("\n=== Level 1: Common CLI LLM Serving ===")
    provider = choose_provider()
    print(f"\nUsing provider: {provider}")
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
            if provider == "groq":
                answer = call_groq(messages)
            else:
                answer = call_ollama(messages)

            messages.append({"role": "assistant", "content": answer})
            print(f"AI: {answer}\n")
        except Exception as exc:
            print(f"ERROR: {exc}\n")


if __name__ == "__main__":
    main()
