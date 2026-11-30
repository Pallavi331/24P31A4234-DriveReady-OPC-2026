# Day 6 – Intent Classification, Structured Output and Multiple AI Agents

## 1. Project Title
**Sweet Crumbs Home Bakery – AI Assistant**

## 2. Objective
The objective of Day 6 is to classify customer intents, generate structured outputs, build workflows using LangGraph, implement conditional routing, and coordinate multiple AI agents.

## 3. Tasks Covered

### Task 1: Intent Classification
- Identified customer intentions from messages.
- Classified requests into categories such as menu enquiries, order enquiries, and general questions.
- Used the classified intent to decide the next action.

### Task 2: Structured Output
- Created structured response formats.
- Used Pydantic models to validate output data.
- Organized AI responses into predefined fields.

### Task 3: LangGraph Workflow
- Created a workflow using LangGraph.
- Defined workflow nodes and edges.
- Managed the flow of information between nodes.

### Task 4: Conditional Routing
- Implemented conditional routing based on customer intent.
- Directed requests to the appropriate processing node.
- Handled different customer requests through separate paths.

### Task 5: Multiple AI Agents
- Designed separate agents for different tasks.
- Coordinated agents to handle customer requests.
- Combined their responses in the workflow.

## 4. Technologies Used
- Python
- Groq API
- LangChain
- LangGraph
- Pydantic
- Structured Output
- AI Agents

## 5. How to Run
1. Install the required Python packages.
2. Set the `GROQ_API_KEY` environment variable.
3. Run the `task.py` file.
4. Enter different bakery-related customer requests.
5. Observe intent classification and conditional routing.

## 6. Learning Outcomes
- Learned how to classify customer intents.
- Understood structured output and data validation.
- Learned to create workflows using LangGraph.
- Understood conditional routing.
- Learned how multiple AI agents can work together.
