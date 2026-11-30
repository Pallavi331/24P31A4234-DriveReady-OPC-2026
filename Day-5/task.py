
# Day 5 - ChromaDB, FAQ Database, RAG and Memory with Checkpointer

import os
from typing import TypedDict

from langchain_groq import ChatGroq
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver


# 1. Groq LLM Setup
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("Please set your GROQ_API_KEY environment variable.")

llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
)


# 2. Bakery FAQ Documents
faq_documents = [
    Document(page_content="Sweet Crumbs Home Bakery accepts orders made in advance."),
    Document(page_content="Customers must place cake orders at least 24 hours in advance."),
    Document(page_content="All cakes are available in eggless versions."),
    Document(page_content="Plum cake costs Rs. 500."),
    Document(page_content="Chocolate cake costs Rs. 650."),
    Document(page_content="Cupcakes cost Rs. 80."),
    Document(page_content="The bakery does not promise specific delivery times.")
]


# 3. Create Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# 4. Create ChromaDB Vector Store
vector_store = Chroma.from_documents(
    documents=faq_documents,
    embedding=embeddings,
    collection_name="bakery_faq",
    persist_directory="./chroma_db"
)

retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)


# 5. RAG Prompt Template
rag_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are the Sweet Crumbs Home Bakery assistant.

        Answer using the FAQ context provided below.
        If the answer is not available in the context,
        say that you will check with the owner.

        Never promise delivery times.
        Reply politely and briefly.

        FAQ Context:
        {context}

        Conversation History:
        {history}
        """
    ),
    ("human", "{question}")
])


# 6. Define LangGraph State
class ChatState(TypedDict):
    question: str
    history: str
    answer: str


# 7. RAG and Chat Node
def answer_question(state: ChatState):

    question = state["question"]

    # Retrieve relevant FAQ documents
    documents = retriever.invoke(question)

    context = "\n".join(
        document.page_content for document in documents
    )

    # Generate answer using retrieved context
    messages = rag_prompt.format_messages(
        context=context,
        history=state.get("history", ""),
        question=question
    )

    response = llm.invoke(messages)
    answer = response.content

    old_history = state.get("history", "")

    new_history = (
        old_history
        + f"\nCustomer: {question}"
        + f"\nAssistant: {answer}"
    )

    return {
        "answer": answer,
        "history": new_history
    }


# 8. Create LangGraph Workflow
workflow = StateGraph(ChatState)

workflow.add_node("answer_question", answer_question)

workflow.add_edge(START, "answer_question")
workflow.add_edge("answer_question", END)


# 9. Configure Memory Checkpointer
memory = MemorySaver()

app = workflow.compile(checkpointer=memory)


# 10. Run AI Assistant
if __name__ == "__main__":

    print("Sweet Crumbs Bakery - RAG Assistant")
    print("Type 'exit' to stop.")

    thread_id = "customer-1"

    history = ""

    while True:

        question = input("\nCustomer: ")

        if question.lower() == "exit":
            print("Thank you!")
            break

        config = {
            "configurable": {
                "thread_id": thread_id
            }
        }

        result = app.invoke(
            {
                "question": question,
                "history": history,
                "answer": ""
            },
            config=config
        )

        history = result["history"]

        print("\nAssistant:", result["answer"])
