import os
import sys
import json
import time
import asyncio
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from litellm import acompletion
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

load_dotenv()
HERE = Path(__file__).parent
LOG_FILE = HERE / "evidence" / "tool_calls.jsonl"
SERVER = StdioServerParameters(command=sys.executable, args=[str(HERE / "server.py")])

INSTRUCTIONS = ("You assist the staff of a small pharmacy in Kumasi. Use the tools to answer stock, "
                "price and expiry questions, and to record sales. Report only what the tools return. "
                "If an item's expiry date has passed, say it is expired and must not be sold. "
                "Before record_sale: if the user gave a brand name or no strength, do not sell; "
                "name the generic match and ask them to confirm the strength. Keep replies short.")


class PharmacyAgent:
    def __init__(self, session, tool_list, max_rounds=6):
        self.session = session
        self.model = os.getenv("LLM_MODEL", "groq/openai/gpt-oss-120b")
        self.max_rounds = max_rounds
        self.specs = [{"type": "function",
                       "function": {"name": t.name, "description": t.description, "parameters": t.inputSchema}}
                      for t in tool_list]

    async def call_tool(self, question, name, args):
        began = time.perf_counter()
        result = await self.session.call_tool(name, args)
        elapsed = round((time.perf_counter() - began) * 1000)
        if getattr(result, "structuredContent", None):
            text = json.dumps(result.structuredContent)
        else:
            text = "\n".join(getattr(part, "text", "") for part in result.content)
        LOG_FILE.parent.mkdir(exist_ok=True)
        with LOG_FILE.open("a") as log:
            log.write(json.dumps({"timestamp": datetime.now().isoformat(timespec="seconds"),
                                  "question": question, "tool": name, "args": args,
                                  "result_summary": text[:200], "duration_ms": elapsed}) + "\n")
        return text

    async def ask(self, question):
        history = [{"role": "system", "content": INSTRUCTIONS}, {"role": "user", "content": question}]
        for _ in range(self.max_rounds):
            response = await acompletion(model=self.model, messages=history, tools=self.specs, temperature=0)
            message = response.choices[0].message
            if not message.tool_calls:
                return message.content
            history.append({"role": "assistant", "content": message.content or "",
                            "tool_calls": [{"id": call.id, "type": "function",
                                            "function": {"name": call.function.name,
                                                         "arguments": call.function.arguments}}
                                           for call in message.tool_calls]})
            for call in message.tool_calls:
                args = json.loads(call.function.arguments or "{}")
                print(f"  tool: {call.function.name} {args}")
                output = await self.call_tool(question, call.function.name, args)
                history.append({"role": "tool", "tool_call_id": call.id, "content": output})
        return f"No final answer after {self.max_rounds} rounds."


async def main(questions):
    async with stdio_client(SERVER) as (reader, writer):
        async with ClientSession(reader, writer) as session:
            await session.initialize()
            tools = (await session.list_tools()).tools
            print("Discovered:", ", ".join(t.name for t in tools))
            agent = PharmacyAgent(session, tools)
            for question in questions:
                print(f"\nQ: {question}")
                print(f"A: {await agent.ask(question)}")


if __name__ == "__main__":
    asyncio.run(main(sys.argv[1:] or ["What does amoxicillin 250mg cost?"]))