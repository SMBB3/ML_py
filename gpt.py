import requests

OLLAMA_API_URL = "http://localhost:11434/api/chat"

MODELS = [
    "nemotron-3-super:cloud",
    "gemma4:31b-cloud"
] #у меня работали только эти модели

def ask_ollama(model, user_input):
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": user_input}
        ],
        "stream": False
    }

    try:
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        return response.json()["message"]["content"]

    except Exception as e:
        return f"Ошибка: {e}"


print("Доступные модели:")
for i, m in enumerate(MODELS, 1):
    print(f"{i}. {m}")

choice = input("Выбери номер модели: ")

if choice.isdigit() and 1 <= int(choice) <= len(MODELS):
    model = MODELS[int(choice) - 1]


print(f"\nИспользуется модель: {model}\n")

while True:
    user_input = input("Ты: ")

    if user_input.lower() in ["exit", "quit"]:
        break

    response = ask_ollama(model, user_input)
    print("AI:", response)