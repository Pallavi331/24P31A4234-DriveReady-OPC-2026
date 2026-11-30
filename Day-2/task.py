
import os
import json
import logging
from openai import OpenAI

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)


# 1. OpenAI SDK Configuration with Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

client = OpenAI(
    api_key=api_key,
    base_url="https://api.groq.com/openai/v1"
)

# Set the model name through an environment variable if needed.
MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


# 2. System Prompt
SYSTEM = """
You are the assistant for Sweet Crumbs Home Bakery.

Menu:
- Plum Cake: Rs. 500
- Chocolate Cake: Rs. 650
- Cupcake: Rs. 80

Rules:
- Orders require 24 hours' notice.
- All cakes have eggless versions.
- If you do not know an answer, say:
  "I'll check with the owner."
- Reply in under 50 words.
- Reply in English or Telugu.
"""


# 3. Bakery Menu Dictionary
MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}


# 4. Order Dictionary
order = {
    "customer": "Customer",
    "items": [
        {"item": "plum cake", "quantity": 1},
        {"item": "cupcake", "quantity": 2}
    ]
}


# 5. Get Price Function
def get_price(item):
    return MENU.get(item.lower(), None)


# 6. Logging Decorator
def log_function(func):
    def wrapper(*args, **kwargs):
        logging.info("Executing function: %s", func.__name__)
        result = func(*args, **kwargs)
        logging.info("Function completed: %s", func.__name__)
        return result
    return wrapper


@log_function
def calculate_total(order_details):
    total = 0

    for entry in order_details["items"]:
        price = get_price(entry["item"])

        if price is None:
            raise ValueError(f"Item not found: {entry['item']}")

        total += price * entry["quantity"]

    return total


# 7. JSON Handling
order_json = json.dumps(order, indent=4)
print("Order in JSON format:")
print(order_json)

order_data = json.loads(order_json)
print("\nConverted JSON back to Python dictionary:")
print(order_data)


# 8. Calculate Order Total
total = calculate_total(order_data)
print("\nTotal Order Price: Rs.", total)


# 9. Chat History
chat_history = [
    {"role": "system", "content": SYSTEM}
]


def chat(question):
    chat_history.append({
        "role": "user",
        "content": question
    })

    response = client.chat.completions.create(
        model=MODEL,
        messages=chat_history
    )

    answer = response.choices[0].message.content

    chat_history.append({
        "role": "assistant",
        "content": answer
    })

    return answer


# 10. Test AI Assistant
if __name__ == "__main__":
    print("\nSweet Crumbs Home Bakery AI Assistant")

    question = "What is the price of a chocolate cake?"
    print("\nCustomer:", question)
    print("Assistant:", chat(question))

    print("\nChat History:")
    print(json.dumps(chat_history, indent=4))
