
# Day 3 - LangChain, Prompt Templates, Memory and CSV Testing

import os
import csv

from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate


# 1. Groq LLM Setup
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# 2. Bakery System Prompt
SYSTEM = """
You are the assistant for Sweet Crumbs Home Bakery.

Facts:
- We bake to order.
- Orders require 24 hours' notice.
- All cakes have eggless versions.

Rules:
- Never promise delivery times.
- If you do not know, say so.
- Reply politely in under 60 words.
"""


# 3. Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    ("human", """
Previous conversation:
{history}

Customer question:
{question}
""")
])


# 4. Conversational Memory
chat_history = []


def get_history():
    return "\n".join(
        f"{entry['role']}: {entry['content']}"
        for entry in chat_history
    )


# 5. AI Assistant Function
def ask(question):
    formatted_prompt = prompt.format_messages(
        history=get_history(),
        question=question
    )

    response = llm.invoke(formatted_prompt)
    answer = response.content

    # Store conversation in memory
    chat_history.append({
        "role": "user",
        "content": question
    })

    chat_history.append({
        "role": "assistant",
        "content": answer
    })

    return answer


# 6. CSV Testing
def test_from_csv(filename="test_cases.csv"):
    print("\n--- CSV TESTING ---")

    with open(filename, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            question = row["question"]

            print("\nQuestion:", question)
            print("Answer:", ask(question))


# 7. Main Program
if __name__ == "__main__":

    print("Sweet Crumbs Home Bakery AI Assistant")

    # Test prompt template and memory
    print("\nQuestion 1:")
    print(ask("What cakes do you offer?"))

    print("\nQuestion 2:")
    print(ask("Do you have eggless cakes?"))

    # Run CSV tests
    test_from_csv()

    # Display conversation memory
    print("\n--- CHAT HISTORY ---")

    for entry in chat_history:
        print(entry["role"], ":", entry["content"])
