# Support Ticket Assistant

A mini support assistant built with **LangGraph, MCP, Ollama, and FastAPI**. It answers order-related questions by calling tools exposed through an MCP server.

## Features

- Uses a local **Qwen3** model through Ollama.
- Uses LangGraph to manage the model and tool-execution flow.
- Exposes MCP tools for checking order status and retrieving the return policy.
- Supports multiple tool calls in a single request.
- Provides a FastAPI `/chat` endpoint.
- Returns a helpful response when an order ID is not found.

## Architecture

```text
Client
  |
  v
FastAPI /chat
  |
  v
LangGraph workflow <----> Ollama (Qwen3)
  |
  v
MCP client
  |
  v
MCP server
  |
  v
Mock order and return-policy services
```

The API receives a question, passes it to the LangGraph workflow, and returns the assistant’s answer. When needed, the model requests an MCP tool call. The workflow executes the tool and sends its result back to the model.

## Tech Stack

- Python
- FastAPI
- LangGraph
- Model Context Protocol (MCP)
- Ollama with Qwen3
- Pydantic

## Project Structure

```text
support-ticket-assistant/
├── app/
│   ├── main.py
│   ├── api.py
│   └── mock_services.py
├── mcp_server/
│   └── server.py
├── mcp_client.py
├── requirements.txt
└── README.md
```

## Prerequisites

- Python installed
- [Ollama](https://ollama.com/) installed
- The Qwen3 model downloaded in Ollama
- Project dependencies installed

Download the model with:

```bash
ollama pull qwen3
```

## Setup

Clone the repository and move into the project directory:

```bash
git clone <your-repository-url>
cd support-ticket-assistant
```

Create and activate a virtual environment.

**Windows PowerShell:**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
pip install -r requirements.txt
```

Make sure Ollama is running and the `qwen3` model is available locally.

## Run the API

From the project root, start the FastAPI application:

```bash
uvicorn app.api:app --reload
```

Open the interactive API documentation:

[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Example Request

Send a `POST` request to `/chat` with:

```json
{
  "question": "Where is order ORD-1001?"
}
```

Example response:

```json
{
  "answer": "The status for your order ORD-1001 is shipped..."
}
```

You can also ask a question that needs multiple tools:

```json
{
  "question": "Check order ORD-1001 and tell me the return policy."
}
```

## Mock Data

This project uses mock order and return-policy data for demonstration. It does not connect to a real order-management system or customer-support platform.

## Current Scope and Limitations

- Each API request is stateless; previous requests are not remembered.
- Order and return-policy information comes from mock services.
- The model runs locally through Ollama.
- This is a learning project and is not intended for production use.

## Future Improvements

- Add automated tests for the API and MCP tools.
- Improve error handling and logging.
- Add conversation history if multi-turn sessions are needed.
- Connect the tools to a real support or order-management system.
