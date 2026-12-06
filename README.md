# Mini AI Coding Agent

An AI-powered coding assistant built with Python, LangChain, and Google's Gemini API. The agent interacts with the local development environment through tool calling, allowing users to manage files, read and write code, and execute shell commands with user approval.

## Overview

Mini AI Coding Agent is a terminal-based coding assistant designed to automate basic software development tasks.

Instead of simply providing code suggestions, the agent can interact with the user's project directory and perform actions using predefined tools.

It uses Google's Gemini model through LangChain to understand natural language instructions, decide which tools to use, execute the required actions, and provide a summary of completed tasks.

## Features

- **AI-powered conversations:** Understands natural language development instructions using Google Gemini.
- **File management:** Lists files and directories within the working directory.
- **File reading:** Reads existing text files to understand project contents.
- **File writing:** Creates new files and updates existing files.
- **Shell command execution:** Executes terminal commands after receiving user approval.
- **Tool calling:** Dynamically selects and invokes tools based on the user's request.
- **Error handling:** Handles tool execution errors and retries temporary model failures.
- **Interactive terminal:** Supports continuous conversations until the user exits.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Google Gemini API | Large language model |
| LangChain | Model integration and tool calling |
| python-dotenv | Environment variable management |
| Subprocess | Shell command execution |

## Architecture

The application follows a tool-calling agent architecture.

1. User submits a natural language instruction.
2. The instruction and conversation history are passed to the Gemini model.
3. The model determines whether a tool is required.
4. If necessary, the model generates a tool call with arguments.
5. The application executes the selected tool.
6. The tool result is returned to the model.
7. The model processes the result and provides a final response.

### Available Tools

| Tool | Description |
|---|---|
| `list_files` | Lists files and directories |
| `read_file` | Reads the contents of a text file |
| `write_file` | Creates or overwrites a text file |
| `run_command` | Executes shell commands with user approval |

## Project Structure

```text
ai-agent/
│
├── agent.py
├── .env
├── .gitignore
├── README.md
│
└── frontend/
    ├── index.html
    ├── home.html
    └── style.css
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_REPOSITORY_URL
cd ai-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
```

Get an API key from:

https://aistudio.google.com/apikey

### 5. Run the agent

```bash
python agent.py
```

## Example Usage

Start the agent:

```text
Mini agent is ready. Type 'exit' to quit.
```

**Example 1: List project files**

```text
You: List all files in the current directory.

Agent: [Lists the available files and directories]
```

**Example 2: Create a frontend directory**

```text
You: Create a folder named frontend.

Agent: [Requests approval to execute the command]
```

**Example 3: Generate a login interface**

```text
You: Create a simple login UI using HTML and CSS inside the frontend folder.

Agent: [Creates index.html and style.css]
```

**Example 4: Create another page**

```text
You: Create a home page and redirect to it after submitting the login form.

Agent: [Creates home.html and updates index.html]
```

## Future Improvements

- Add project-aware code analysis.
- Implement safe file and directory access restrictions.
- Add file-editing and patch-based updates.
- Introduce automated testing and debugging tools.
- Add Git integration for version control operations.
- Support multiple LLM providers.
- Implement conversation memory and context management.
- Add structured execution logs and improved error handling.
- Develop a VS Code extension or graphical interface.

## Project Status

Currently implemented as a command-line AI coding agent with file management, file creation, and user-approved shell command execution.

More advanced coding, testing, and debugging capabilities are planned.

## License

MIT License (add a LICENSE file if you choose to distribute the project under this license).