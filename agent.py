import os
from dotenv import load_dotenv
from google import genai
import time
import subprocess

from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain.messages import SystemMessage, HumanMessage, ToolMessage


load_dotenv()

if not os.getenv("GOOGLE_API_KEY"):
    raise ValueError("GOOGLE_API_KEY not found in .env file")



model = init_chat_model(
    "google_genai:gemini-3.6-flash"
)


SYSTEM_PROMPT = """You are a CODING AGENT running in a VS Code terminal.
you can list files, read files, write files, and run shell commands.
use your tools to complete the user's task then briefly explain what you did.
The working directory is the folder the user launched the agent from. """




@tool
def list_files(path: str = ".") -> str:
    """List the files in a directory. Folders end with /."""

    entries = []

    for entry in os.scandir(path):
        entries.append(entry.name + ("/" if entry.is_dir() else ""))

    return "\n".join(sorted(entries)) or "(empty directory)"


@tool
def read_file(path: str) -> str:
    """Read a text file and return its contents."""

    with open(path, "r", encoding="utf-8") as f:
        return f.read()


@tool
def write_file(path: str, content: str) -> str:
    """Create or overwrite a text file with the given content."""

    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

    return f"Saved {path} ({len(content)} characters)"


@tool
def run_command(command: str) -> str:
    """Run a shell command and return its output. The user approves it first."""

    answer = input(f"  Run '{command}'? [y/N] ")

    if answer.strip().lower() != "y":
        return "The user declined to run this command."

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=120
    )

    output = (result.stdout + result.stderr).strip()

    return output or f"(no output, exit code {result.returncode})"




TOOLS = {
    "list_files": list_files,
    "read_file": read_file,
    "write_file": write_file,
    "run_command": run_command,
}

model_with_tools = model.bind_tools(list(TOOLS.values()))




def run_tool(tool_call):

    name = tool_call["name"]
    args = tool_call["args"]

    print(f"  tool: {name}({args})")

    try:
        return str(TOOLS[name].invoke(args))

    except Exception as error:
        return f"Error: {error}"






def run_agent(messages):

    while True:

        # Retry if Gemini is temporarily unavailable
        for attempt in range(3):
            try:
                response = model_with_tools.invoke(messages)
                break

            except Exception as error:
                if attempt == 2:
                    raise error

                print(f"Gemini temporarily unavailable. Retrying... ({attempt + 1}/3)")
                time.sleep(2 ** (attempt + 1))

        messages.append(response)

        # No tool calls means the model is done
        if not response.tool_calls:

            if isinstance(response.content, str):
                return response.content

            return "\n".join(
                block["text"]
                for block in response.content
                if block.get("type") == "text"
            )

        # Execute tool calls
        for tool_call in response.tool_calls:

            result = run_tool(tool_call)

            messages.append(
                ToolMessage(
                    content=result,
                    tool_call_id=tool_call["id"]
                )
            )



def main():

    messages = [ SystemMessage(content=SYSTEM_PROMPT)]

    print("Mini agent is ready. Type 'exit' to quit.")

    while True:

        user_input = input("\nYou: ")

        if user_input.strip().lower() in ("exit", "quit"):
            break

        messages.append(HumanMessage(content=user_input))

        try:
            reply = run_agent(messages)
            print(f"\nAgent: {reply}")

        except Exception as error:
            print(f"\nAgent Error: {error}")


if __name__ == "__main__":
    main()