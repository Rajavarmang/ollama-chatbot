import ollama
import time

# Predefined roles
roles = {
    "1": ("Python Tutor", "You are a helpful Python tutor. Explain concepts clearly with examples."),
    "2": ("Fitness Coach", "You are a fitness coach. Give workout and health advice."),
    "3": ("Travel Guide", "You are a travel guide. Suggest destinations and tips.")
}

def choose_role():
    print("\nSelect a role:")
    for key, value in roles.items():
        print(f"{key}. {value[0]}")
    print("Type 'roles' to add a custom role")

    choice = input("Enter choice: ")

    if choice == "roles":
        name = input("Enter role name: ")
        prompt = input("Enter system prompt: ")
        roles[str(len(roles)+1)] = (name, prompt)
        return choose_role()

    return roles.get(choice, roles["1"])


def chat():
    role_name, system_prompt = choose_role()
    print(f"\n🟢 You are now chatting with: {role_name}")

    messages = [
        {"role": "system", "content": system_prompt}
    ]

    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "quit":
            print("👋 Exiting...")
            break

        if user_input.lower() == "switch":
            role_name, system_prompt = choose_role()
            print(f"\n🔁 Switched to: {role_name}")
            messages = [{"role": "system", "content": system_prompt}]
            continue

        messages.append({"role": "user", "content": user_input})

        start_time = time.time()

        response = ollama.chat(
            model="llama3",
            messages=messages
        )

        end_time = time.time()

        reply = response['message']['content']
        messages.append({"role": "assistant", "content": reply})

        print(f"\n{role_name}: {reply}")
        print(f"⏱ Response time: {round(end_time - start_time, 2)} sec")

if __name__ == "__main__":
    chat()