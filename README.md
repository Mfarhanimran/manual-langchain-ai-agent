# 🤖 Manual LangChain AI Agent

This project demonstrates how to build a **Tool Calling AI Agent manually** using LangChain instead of relying on high-level helper functions like `create_agent()`.

The goal of this project is to understand how AI agents work internally by implementing the complete agent loop from scratch.

---

## Features

* Manual Agent Loop
* Human-in-the-Loop interaction
* Tool Calling with LangChain
* Weather Tool using OpenWeather API
* News Search Tool using Tavily API
* Conversation History Management
* Mistral Large LLM Integration

---

## Tech Stack

* Python
* LangChain
* Mistral AI
* Tavily Search API
* OpenWeather API
* Requests
* python-dotenv

---

## Project Structure

```
project/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/manual-langchain-ai-agent.git
```

Move into the project directory:

```bash
cd manual-langchain-ai-agent
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file and add your API keys.

```env
MISTRAL_API_KEY=your_api_key

OPENWEATHER_API_KEY=your_api_key

TAVILY_API_KEY=your_api_key
```

---

## How It Works

Instead of using:

```python
create_agent(...)
```

this project manually performs the complete agent workflow:

1. User sends a prompt.
2. The LLM decides whether a tool is required.
3. The tool call is detected.
4. The appropriate Python function is executed.
5. The tool output is wrapped in a `ToolMessage`.
6. The result is sent back to the LLM.
7. The LLM generates the final answer.

This approach helps understand the internal execution flow of modern AI agents.

---

## Example

User:

```
What's the weather in Karachi?
```

↓

LLM requests the Weather Tool

↓

Python executes the API request

↓

Tool result is returned

↓

LLM produces the final response.

---

## APIs Used

* OpenWeather API
* Tavily Search API
* Mistral Large

---

## Future Improvements

* Multiple tool support
* Streaming responses
* Memory
* RAG integration
* Web search
* Multi-agent workflows
* LangGraph implementation

---

## Learning Outcome

This project helped me understand:

* Tool Calling
* Agent Loop
* HumanMessage
* AIMessage
* ToolMessage
* Message History
* Function Calling
* AI Agent Architecture
* LangChain Fundamentals

---

## License

This project is open source and available under the MIT License.
