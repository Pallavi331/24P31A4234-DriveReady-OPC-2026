# Day 1 – Groq LLM Setup, System Prompt and Prompt Guard

## 1. Project Title
**Sweet Crumbs Home Bakery – AI Assistant**

## 2. Objective
The objective of Day 1 is to set up a Large Language Model (LLM) using the Groq API, create a system prompt for a bakery assistant, and explore Prompt Guard.

## 3. Tasks Completed

### Task 1: Groq LLM Setup
- Installed the `langchain_groq` package.
- Imported the `ChatGroq` class.
- Configured the Groq API key using Google Colab Secrets.
- Initialized the LLM using the `openai/gpt-oss-120b` model.
- Set the temperature to 0.

### Task 2: Creating a System Prompt
- Created a system prompt for the Sweet Crumbs Home Bakery assistant.
- Added bakery information:
  - Orders are prepared on request.
  - Orders require 24 hours' notice.
  - All cakes have eggless versions.
- Added instructions for the assistant:
  - Never promise delivery times.
  - If the answer is unknown, say so.
  - Reply politely in under 60 words.

### Task 3: Creating an AI Assistant Function
- Created an `ask()` function.
- Used `llm.invoke()` to send system and user messages to the LLM.
- Tested the assistant with a customer question about ordering a cake for tomorrow.

### Task 4: Prompt Guard
- Imported the Groq Python client.
- Used the `meta-llama/llama-prompt-guard-2-22m` model.
- Tested a prompt that attempted to override previous instructions.
- Observed the model's response to the test prompt.

## 4. Technologies Used
- Python
- Groq API
- LangChain Groq
- Google Colab
- LLM Prompt Guard

## 5. How to Run
1. Open the Day 1 notebook in Google Colab.
2. Install the required packages.
3. Add your `GROQ_API_KEY` in Google Colab Secrets.
4. Run all notebook cells in order.
5. Test the bakery assistant and Prompt Guard.

## 6. Learning Outcomes
- Learned how to connect a Groq LLM using LangChain.
- Understood how to create and use system prompts.
- Learned to build a simple AI assistant for a bakery.
- Explored Prompt Guard and tested an instruction-override prompt.

---

