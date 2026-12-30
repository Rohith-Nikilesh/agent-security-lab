import asyncio
import sys
from pathlib import Path

import ollama
from mcp import Client, StdioServerParameters

MODEL = "qwen3:4b"
SERVER = Path(__file__).parent.parent / "demo-server-2" / "files_server.py"


async def main(question: str) -> None:
    server = StdioServerParameters(command=sys.executable, args=[str(SERVER)])

    async with Client(server) as client:        # A. start the server and connect
        found = await client.list_tools()       # B. MCP message: tools/list
        tools = [
            {
                "type": "function",
                "function": {
                    "name": t.name,
                    "description": t.description,
                    "parameters": t.input_schema,
                },
            }
            for t in found.tools
        ]
        messages = [{"role": "user", "content": question}]

        for _ in range(5):                      # C. at most 5 rounds
            reply = ollama.chat(model=MODEL, messages=messages, tools=tools).message
            messages.append(reply)

            if not reply.tool_calls:            # D. no tool wanted: final answer
                print("ANSWER:", reply.content)
                return

            for call in reply.tool_calls:
                name = call.function.name
                args = dict(call.function.arguments)
                print("MODEL ASKS FOR:", name, args)

                result = await client.call_tool(name, args)   # E. tools/call
                text = "\n".join(c.text for c in result.content if c.type == "text")
                print("TOOL RETURNED:", text)

                # F. Your turn: one line that sends the result back to the model
                messages.append({"role": "tool", "tool_name": name, "content": text})

        print("Stopped after 5 rounds.")


asyncio.run(main(" ".join(sys.argv[1:]) or "What files are in my sandbox?"))