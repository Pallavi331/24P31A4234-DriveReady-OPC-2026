
# Day 6 - Intent Classification, Structured Output,
# LangGraph, Conditional Routing and Multiple AI Agents

import os
from typing import TypedDict, Literal

from pydantic import BaseModel, Field
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, START, END


# 1. Groq LLM Setup
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# 2. Structured Output Model for Intent Classification
class IntentResult(BaseModel):
    intent: Literal["menu", "order", "general"] = Field(
        description="Customer intent category"
    )


# 3. Structured Output Model for Assistant Response
class BakeryResponse(BaseModel):
    answer: str = Field(
        description="Polite response to the customer"
    )
    category: str = Field(
        description="Category of the customer request"
    )


# 4. Create Structured LLMs
intent_llm = llm.with_structured_output(IntentResult)

response_llm = llm.with_structured_output(BakeryResponse)


# 5. Define LangGraph State
class BakeryState(TypedDict):
    question: str
    intent: str
    answer: str


# 6. Intent Classification Node
def classify_intent(state: BakeryState):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            Classify the customer message into one category:
            - menu: Questions about bakery products and prices.
            - order: Questions about placing or managing orders.
            - general: Other bakery-related questions.
            Return the result in the required structured format.
            """
        ),
        ("human", "{question}")
    ])

    messages = prompt.format_messages(
        question=state["question"]
    )

    result = intent_llm.invoke(messages)

    return {"intent": result.intent}


# 7. Menu Agent
def menu_agent(state: BakeryState):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are the Menu Agent for Sweet Crumbs Home Bakery.

            Menu:
            - Plum Cake: Rs. 500
            - Chocolate Cake: Rs. 650
            - Cupcake: Rs. 80

            Answer menu questions politely and accurately.
            """
        ),
        ("human", "{question}")
    ])

    result = response_llm.invoke(
        prompt.format_messages(question=state["question"])
    )

    return {"answer": result.answer}


# 8. Order Agent
def order_agent(state: BakeryState):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are the Order Agent for Sweet Crumbs Home Bakery.

            Rules:
            - Orders require 24 hours' notice.
            - All cakes have eggless versions.
            - Ask the customer for missing order details.
            - Never promise delivery times.
            """
        ),
        ("human", "{question}")
    ])

    result = response_llm.invoke(
        prompt.format_messages(question=state["question"])
    )

    return {"answer": result.answer}


# 9. General Agent
def general_agent(state: BakeryState):

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            """
            You are the General Assistant for Sweet Crumbs Home Bakery.

            Answer politely and briefly.
            Do not invent bakery information.
            If you do not know an answer, say you will
            check with the owner.
            """
        ),
        ("human", "{question}")
    ])

    result = response_llm.invoke(
        prompt.format_messages(question=state["question"])
    )

    return {"answer": result.answer}


# 10. Conditional Routing
def route_intent(state: BakeryState):

    if state["intent"] == "menu":
        return "menu_agent"

    elif state["intent"] == "order":
        return "order_agent"

    return "general_agent"


# 11. Build LangGraph Workflow
workflow = StateGraph(BakeryState)

workflow.add_node("classify_intent", classify_intent)
workflow.add_node("menu_agent", menu_agent)
workflow.add_node("order_agent", order_agent)
workflow.add_node("general_agent", general_agent)

workflow.add_edge(START, "classify_intent")

workflow.add_conditional_edges(
    "classify_intent",
    route_intent,
    {
        "menu_agent": "menu_agent",
        "order_agent": "order_agent",
        "general_agent": "general_agent"
    }
)

workflow.add_edge("menu_agent", END)
workflow.add_edge("order_agent", END)
workflow.add_edge("general_agent", END)

app = workflow.compile()


# 12. Run the AI Assistant
if __name__ == "__main__":

    print("Sweet Crumbs Home Bakery - Multi-Agent Assistant")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nCustomer: ")

        if question.lower() == "exit":
            print("Thank you for visiting Sweet Crumbs!")
            break

        result = app.invoke({
            "question": question,
            "intent": "",
            "answer": ""
        })

        print("\nDetected Intent:", result["intent"])
        print("Assistant:", result["answer"])
