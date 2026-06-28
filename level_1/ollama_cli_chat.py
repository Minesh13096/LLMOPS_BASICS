import httpx

from config import OLLAMA_BASE_URL, OLLAMA_MODEL, load_system_prompt


def call_ollama(messages: list[dict], temperature: float = 0.3) -> str:
    url = f"{OLLAMA_BASE_URL}/api/chat"

    payload = {
        "model": OLLAMA_MODEL,
        "messages": messages,
        "stream": False,
        "options": {
            "temperature": temperature
        }
    }

    response = httpx.post(url, json=payload, timeout=120)
    response.raise_for_status()
    data = response.json()

    return data.get("message", {}).get("content", "")


def main():
    print("\n=== Level 1: Ollama CLI Chat ===")
    print("Make sure Ollama is running and model is pulled:")
    print(f"ollama pull {OLLAMA_MODEL}")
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
            answer = call_ollama(messages)
            messages.append({"role": "assistant", "content": answer})
            print(f"AI: {answer}\n")
        except Exception as exc:
            print(f"ERROR: {exc}\n")


if __name__ == "__main__":
    main()
