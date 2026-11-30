# Drive Ready – AI Agents | One Person Company (OPC) Initiative

**Department of Technical Training, Aditya University**

*Practical Learning Program: Building AI Agents and LLM-Powered Applications for One Person Companies (OPC)*

---

## 📌 Repository Overview

This repository contains the practical assignments, source code, and documentation completed as part of the **Drive Ready – AI Agents | One Person Company (OPC) Initiative** conducted by the **Department of Technical Training, Aditya University**.

The program focuses on developing practical knowledge of Large Language Models (LLMs), prompt engineering, structured outputs, memory management, tool integration, Retrieval-Augmented Generation (RAG), and multi-agent systems.

The training progresses from basic LLM concepts to developing intelligent AI applications that can perform real-world tasks.

The practical exercises are based on **KLG Ancient World**, a digital cultural heritage initiative focused on preserving ancient knowledge, historical scripts, sacred routes, and interactive storytelling through AI.

---

## 📂 Repository Structure

The repository is organized into separate folders for each training day.

```text
.
├── README.md
│
├── Day-1/
│   ├── README.md
│   └── task.py
│
├── Day-2/
│   ├── README.md
│   └── task.py
│
├── Day-3/
│   ├── README.md
│   └── task.py
│
├── Day-4/
│   ├── README.md
│   └── task.py
│
├── Day-5/
│   ├── README.md
│   └── task.py
│
└── Day-6/
    ├── README.md
    └── task.py
```

Each day contains:
- **README.md:** Explanation of the tasks, implementation, technologies, and learning outcomes.
- **task.py:** Python source code for the practical exercises.

---

## 🗓️ Curriculum & Day-by-Day Roadmap

| Day | Topic | Main Concepts and Practical Work |
|---|---|---|
| **Day 1** | Groq LLM Setup, System Prompts and Prompt Guard | Groq API configuration, LLM initialization, system prompt creation, bakery AI assistant, and Prompt Guard testing. |
| **Day 2** | OpenAI SDK, Menu Dictionary, JSON and Chat History | OpenAI-compatible Groq API, Python dictionaries, menu and order management, JSON conversion, functions, decorators, and chat history. |
| **Day 3** | LangChain, Prompt Templates, Memory and CSV Testing | LangChain integration, reusable prompt templates, conversational memory, and testing questions using CSV files. |
| **Day 4** | Google Sheets, Pydantic, Tools and AI Agents | Google Sheets integration concepts, structured data validation, custom tools, AI agent creation, and order management. |
| **Day 5** | ChromaDB, FAQ Database, RAG and Memory | Vector database creation, FAQ storage, embedding-based retrieval, RAG implementation, and conversation memory with checkpointers. |
| **Day 6** | Intent Classification, Structured Output and Multi-Agent Systems | Intent classification, Pydantic structured outputs, LangGraph workflows, conditional routing, and specialized AI agents. |

### Task Implementation and Documentation

| Day | Source Code | Documentation |
|---|---|---|
| Day 1 | [task.py](Day-1/task.py) | [Day-1 README](Day-1/README.md) |
| Day 2 | [task.py](Day-2/task.py) | [Day-2 README](Day-2/README.md) |
| Day 3 | [task.py](Day-3/task.py) | [Day-3 README](Day-3/README.md) |
| Day 4 | [task.py](Day-4/task.py) | [Day-4 README](Day-4/README.md) |
| Day 5 | [task.py](Day-5/task.py) | [Day-5 README](Day-5/README.md) |
| Day 6 | [task.py](Day-6/task.py) | [Day-6 README](Day-6/README.md) |

---

## 🛠️ Global Tech Stack & Prerequisites

### Programming Language
- Python 3.10 or above

### Technologies and Frameworks
- Python
- Groq API
- LangChain
- LangGraph
- OpenAI SDK
- Pydantic
- ChromaDB
- Hugging Face Embeddings
- Google Sheets
- JSON
- CSV

### Installation

Install the required Python packages using:

```bash
pip install langchain-groq langchain-core langchain langgraph openai pydantic chromadb langchain-chroma langchain-huggingface sentence-transformers
```

Additional packages may be required depending on the individual day's implementation.

### API Key Configuration

The practical programs use an API key to connect to the language model.

Set the `GROQ_API_KEY` environment variable before running the applicable programs.

**Windows PowerShell:**

```powershell
$env:GROQ_API_KEY="your-api-key"
```

**Linux / macOS:**

```bash
export GROQ_API_KEY="your-api-key"
```

For Google Colab, API keys can be configured using Colab Secrets.

> **Security Warning:** Never hardcode API keys in Python files or upload secret credentials to GitHub.

---

## 🏢 The OPC Enterprise Context: KLG Ancient World

The training exercises introduce practical AI application development through the **KLG Ancient World** initiative.

The project focuses on using modern AI technologies to support digital cultural heritage and historical knowledge.

### Key Areas

- **Ancient Scripts:** Learning and exploring historical writing systems such as Brahmi, Grantha, Latin, and Sanskrit.
- **Historical Narratives:** Working with Puranic stories and regional Sthala Puranas.
- **Cultural Heritage Routes:** Exploring historical and sacred locations.
- **MythiLens Application:** An AI-supported heritage exploration concept involving interactive learning, storytelling, and educational experiences.

### AI Capabilities Explored

- Intelligent question answering.
- Prompt engineering and response control.
- Structured information extraction.
- Tool-based task execution.
- Knowledge retrieval using RAG.
- Conversation memory and state management.
- Intent classification and conditional routing.
- Multiple specialized AI agents.

---

## 🚀 Running the Tasks

### 1. Local Python Execution

Navigate to the required day folder and execute its Python file.

Example:

```bash
cd Day-1
python task.py
```

For another training day, replace `Day-1` with the corresponding folder name.

### 2. Install Dependencies

Install the packages required for the selected task before execution.

### 3. Configure API Credentials

Set the required API key as an environment variable. Do not expose credentials in the repository.

### 4. Execute the Program

Run the Python script and provide the required inputs to test its functionality.

### 5. Review Documentation

Refer to the README.md file inside each day folder to understand the task objectives, implementation, and learning outcomes.

---

## 📚 Overall Learning Outcomes

Through this six-day practical training program, the following concepts were explored:

1. Understanding Large Language Models and prompt engineering.
2. Connecting language models through APIs.
3. Working with Python dictionaries, JSON, and functions.
4. Building applications using LangChain.
5. Managing conversation history and memory.
6. Integrating external services and structured data.
7. Creating tools and AI agents.
8. Building vector databases and RAG applications.
9. Implementing workflows using LangGraph.
10. Developing intent-based routing and multi-agent systems.

---

## 📜 Acknowledgements

This repository documents the practical learning and implementation activities completed as part of the **Drive Ready – AI Agents | One Person Company (OPC) Initiative**, organized by the **Department of Technical Training, Aditya University**.

The program provided an opportunity to explore AI technologies and develop practical skills in building LLM-powered applications and intelligent agents.

---

**Repository maintained as part of the Drive Ready – AI Agents | OPC Initiative.**
