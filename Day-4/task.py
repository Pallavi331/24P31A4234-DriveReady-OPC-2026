
# Day 4 - Google Sheets, Pydantic, Tools and AI Agent

import os
import json
from datetime import datetime

from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.tools import tool
from langchain.agents import create_agent


# 1. Groq LLM Setup
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# 2. Pydantic Model for Customer Orders
class BakeryOrder(BaseModel):
    customer_name: str = Field(description="Customer name")
    item: str = Field(description="Bakery item")
    quantity: int = Field(gt=0, description="Order quantity")
    phone: str = Field(description="Customer phone number")


# 3. Bakery Menu
MENU = {
    "plum cake": 500,
    "chocolate cake": 650,
    "cupcake": 80
}


# 4. Tool: Check Menu Price
@tool
def get_price(item: str) -> str:
    """Get the price of a bakery item."""
    price = MENU.get(item.lower())

    if price is None:
        return "Item not found in the menu."

    return f"{item}: Rs. {price}"


# 5. Tool: Calculate Order Total
@tool
def calculate_total(item: str, quantity: int) -> str:
    """Calculate the total price of a bakery order."""
    price = MENU.get(item.lower())

    if price is None:
        return "Item not found."

    if quantity <= 0:
        return "Quantity must be greater than zero."

    return f"Total price: Rs. {price * quantity}"


# 6. Tool: Save Order
@tool
def save_order(
    customer_name: str,
    item: str,
    quantity: int,
    phone: str
) -> str:
    """Validate and save a bakery order locally as JSON."""

    try:
        order = BakeryOrder(
            customer_name=customer_name,
            item=item,
            quantity=quantity,
            phone=phone
        )

        order_data = order.model_dump()
        order_data["created_at"] = datetime.now().isoformat()

        with open("orders.json", "a", encoding="utf-8") as file:
            file.write(json.dumps(order_data) + "\n")

        return "Order validated and saved successfully."

    except Exception as error:
        return f"Could not save order: {error}"


# 7. Create AI Agent with Tools
tools = [
    get_price,
    calculate_total,
    save_order
]

agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are the assistant for Sweet Crumbs Home Bakery.

    Menu:
    - Plum Cake: Rs. 500
    - Chocolate Cake: Rs. 650
    - Cupcake: Rs. 80

    Rules:
    - Orders require 24 hours' notice.
    - All cakes have eggless versions.
    - Use the available tools for prices and orders.
    - Ask for missing order details.
    - Never promise delivery times.
    - Reply politely.
    """
)


# 8. Run AI Agent
if __name__ == "__main__":

    print("Sweet Crumbs Home Bakery AI Agent")
    print("Type 'exit' to stop.")

    while True:
        question = input("\nCustomer: ")

        if question.lower() == "exit":
            print("Thank you!")
            break

        response = agent.invoke({
            "messages": [
                {"role": "user", "content": question}
            ]
        })

        print("\nAssistant:", response["messages"][-1].content)
