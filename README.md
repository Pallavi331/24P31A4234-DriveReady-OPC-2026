# Day 2 – OpenAI SDK, Menu Dictionary, JSON and Chat History

## 1. Project Title
**Sweet Crumbs Home Bakery – AI Assistant**

## 2. Objective
The objective of Day 2 is to connect to the Groq API using the OpenAI SDK, manage bakery menu and order details using Python dictionaries, work with JSON data, create reusable functions, and maintain chat history.

## 3. Tasks Completed

### Task 1: OpenAI SDK with Groq
- Imported the OpenAI SDK.
- Configured the Groq API using its OpenAI-compatible API endpoint.
- Created an AI assistant using a system prompt.

### Task 2: Bakery Menu Dictionary
- Created a Python dictionary containing bakery menu items and prices.
- Added plum cake, chocolate cake, and cupcake details.
- Retrieved item prices using dictionary lookup.

### Task 3: Order Management
- Created a Python dictionary to store customer order details.
- Used menu information to calculate order prices.

### Task 4: JSON Handling
- Converted Python dictionaries into JSON strings using `json.dumps()`.
- Converted JSON strings back into Python dictionaries using `json.loads()`.

### Task 5: Functions and Logging
- Created a `get_price()` function to retrieve menu prices.
- Used a logging decorator to track function execution.

### Task 6: Chat History
- Maintained conversation history using a Python list.
- Stored user messages and assistant responses.
- Used chat history while communicating with the AI assistant.

## 4. Technologies Used
- Python
- OpenAI SDK
- Groq API
- JSON
- Python Dictionaries
- Logging

## 5. How to Run
1. Install the required package using `pip install openai`.
2. Set the `GROQ_API_KEY` environment variable.
3. Run the `task.py` file.
4. Test the bakery menu, order price calculation, JSON handling, and AI assistant.

## 6. Learning Outcomes
- Learned to connect the OpenAI SDK with the Groq API.
- Understood Python dictionaries and JSON conversion.
- Learned to create reusable functions and decorators.
- Understood how to maintain chat history in an AI application.
