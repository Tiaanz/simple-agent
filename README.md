# Simple Agent

Simple Agent is a Python-based project designed to interact with multiple MCP (Model Context Protocol) servers and provide a seamless chat interface. It leverages the Gemini model for generative AI tasks and supports tool integration for enhanced functionality.

---

## Features

- **Interactive Chat Loop**: Engage in real-time conversations with the agent.
- **MCP Server Integration**: Connect to multiple MCP servers and utilize their tools.
- **Gemini Model Support**: Powered by the Gemini generative AI model for advanced responses.
- **Tool Conversion**: Convert MCP tools to Gemini-compatible functions.

---

## Prerequisites

- Python 3.14 or higher
- Install the required dependencies listed in `pyproject.toml`.

---

## Installation

1. Clone the repository:

   ```bash
   git clone <repository-url>
   cd simple-agent
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Make the `run_main.sh` script executable:
   ```bash
   chmod +x run_main.sh
   ```

---

## Usage

1. Start the agent by running the `run_main.sh` script:

   ```bash
   ./run_main.sh
   ```

2. Provide the paths to MCP server scripts as arguments:

   ```bash
   python main.py weather=/path/to/weather.py file=/path/to/file-system.py
   ```

3. Interact with the agent in the terminal. Type your queries and receive responses in real-time.

---

## Project Structure

- `agent.py`: Contains the `Agent` class for managing the chat loop and processing queries.
- `main.py`: Entry point for the application.
- `mcp_client.py`: Handles connections to MCP servers and tool registry.
- `until.py`: Utility functions, including MCP-to-Gemini tool conversion.
- `system_prompt.md`: Defines the system's behavior and tool usage rules.
- `run_main.sh`: Bash script to run the main application.

---
