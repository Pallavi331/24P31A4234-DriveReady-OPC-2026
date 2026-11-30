# Day 1 – Groq LLM Setup, System Prompt and Prompt Guard

## Project
Sweet Crumbs Home Bakery – AI Assistant

## Objective
To set up a Groq Large Language Model (LLM), create a system prompt for a bakery assistant, and explore Prompt Guard for handling unsafe or malicious prompts.

## Tasks Completed

### 1. Groq LLM Setup
- Installed the `langchain_groq` package.
- Imported `ChatGroq`.
- Configured the Groq API key using Google Colab Secrets.
- Initialized the LLM using the `openai/gpt-oss-120b` model.

### 2. System Prompt
- Created a system prompt for the Sweet Crumbs Home Bakery assistant.
- Defined bakery rules and information:
  - Orders require 24 hours' notice.
  - All cakes have eggless versions.
  - Never promise delivery times.
  - Reply politely in under 60 words.
- Created an `ask()` function to send questions to the LLM.
- Tested the assistant with a customer question.

### 3. Prompt Guard
- Imported the Groq Python client.
- Used the `meta-llama/llama-prompt-guard-2-22m` model.
- Tested a prompt containing an attempt to override previous instructions.
- Observed the model's response.

## Technologies Used
- Python
- Groq API
- LangChain Groq
- Google Colab
- LLM Prompt Guard

## How to Run
1. Open the Day 1 notebook in Google Colab.
2. Install the required packages.
3. Add your `GROQ_API_KEY` in Google Colab Secrets.
4. Execute the notebook cells in order.
5. Test the bakery assistant and Prompt Guard.

## Learning Outcome
Learned how to connect a Groq LLM, create and use system prompts, and experiment with Prompt Guard.

---
**Day 1 – DriveReady OPC 2026**
