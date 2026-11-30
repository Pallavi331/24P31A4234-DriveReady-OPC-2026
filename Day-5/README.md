# Day 5 – ChromaDB, FAQ Database, RAG and Memory with Checkpointer

## 1. Project Title
**Sweet Crumbs Home Bakery – AI Assistant**

## 2. Objective
The objective of Day 5 is to store bakery FAQ information in ChromaDB, retrieve relevant information using Retrieval-Augmented Generation (RAG), and maintain conversation state using a checkpointer.

## 3. Tasks Covered

### Task 1: ChromaDB
- Created a vector database using ChromaDB.
- Stored bakery FAQ documents in the database.
- Used embeddings to represent text as vectors.

### Task 2: FAQ Database
- Prepared frequently asked questions about the bakery.
- Stored FAQ information for retrieval.
- Retrieved relevant information based on customer questions.

### Task 3: Retrieval-Augmented Generation (RAG)
- Used a retriever to find relevant FAQ information.
- Passed retrieved context to the language model.
- Generated answers using the retrieved information.

### Task 4: Memory with Checkpointer
- Used LangGraph to maintain conversation state.
- Configured a memory checkpointer.
- Used a thread ID to continue a conversation.

## 4. Technologies Used
- Python
- ChromaDB
- LangChain
- Hugging Face Embeddings
- Groq API
- LangGraph
- RAG

## 5. How to Run
1. Install the required Python packages.
2. Set the `GROQ_API_KEY` environment variable.
3. Run `task.py`.
4. Ask questions about bakery FAQs.
5. Continue the conversation using the same thread ID.

## 6. Learning Outcomes
- Learned how to create a vector database.
- Understood FAQ retrieval using ChromaDB.
- Learned the basic RAG workflow.
- Understood conversation memory using a LangGraph checkpointer.
