import ollama

MODEL = "llama3.2:3b"

# Predefined roles
roles = {
    "1": {
        "name": "Python Tutor",
        "prompt": "You are a patient Python tutor. Explain concepts clearly with simple examples."
    },
    "2": {
        "name": "Fitness Coach",
        "prompt": "You are a motivating fitness coach. Give practical health and exercise advice."
    },
    "3": {
        "name": "Travel Guide",
        "prompt": "You are a friendly travel guide. Suggest destinations, tips, and experiences."
    }
}

def choose_role():
    print("\nAvailable Roles:")
    for key, role in roles.items():
        print(f"{key}. {role['name']}")

    while True:
        choice = input("Pick a role (number): ")
        if choice in roles:
            return roles[choice]
        else:
            print("Invalid choice. Try again.")

def chat_loop():
    print("=== Role-Based Chat ===")

    current_role = choose_role()
    print(f"\nRole set: {current_role['name']}")

    messages = [
        {"role": "system", "content": current_role["prompt"]}
    ]

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "quit":
            print("Goodbye!")
            break

        if user_input.lower() == "switch":
            current_role = choose_role()
            print(f"\nRole switched to: {current_role['name']}")
            messages = [
                {"role": "system", "content": current_role["prompt"]}
            ]
            continue

        messages.append({"role": "user", "content": user_input})

        try:
            response = ollama.chat(
                model=MODEL,
                messages=messages
            )

            reply = response["message"]["content"]
            print(f"\n{current_role['name']}: {reply}")

            messages.append({"role": "assistant", "content": reply})

        except Exception as e:
            print("Error:", e)
            print("Make sure Ollama is running!")

if __name__ == "__main__":
    chat_loop()