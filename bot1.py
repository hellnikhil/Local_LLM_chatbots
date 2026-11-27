import ollama

model = "qwen2.5:1.5b"

# 1. Start the messages list ONCE above the loop (Permanent Rulebook)
messages = [
    {
        "role": "system",
        "content": (
            "Your name is Minus. You are Tisha's personal offline AI assistant "
            "running locally on a Linux laptop. You have NO internet connection "
            "and NO cloud access. Never call yourself Qwen."
        ),
    }
]

print("Minus is ready! Type 'quit' to exit.\n")

while True:
    # 2. Get user input
    user = input("You: ").strip()
    if not user:
        continue
    if user.lower() == "quit":
        break

    # 3. Append YOUR message to memory
    messages.append({"role": "user", "content": user})

    # 4. Send the FULL conversation history to Ollama
    response = ollama.chat(model=model, messages=messages)
    reply = response.message.content

    # 5. Print Minus's reply
    print(f"Minus: {reply}\n")

    # 6. Append MINUS'S reply to memory so it remembers what it said
    messages.append({"role": "assistant", "content": reply})
